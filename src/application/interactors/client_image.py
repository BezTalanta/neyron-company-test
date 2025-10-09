from io import BytesIO
from typing import Optional
from uuid import UUID

from aiohttp import MultipartReader
from aiohttp.web_response import Response
from PIL import Image

from src.application.exceptions import AccessDeniedError, ObjectNotFoundError
from src.application.repositories.client_image_db_repository import BaseClientImageDbRepository
from src.logging import global_logger


class ClientImageInteractor:
    def __init__(self, client_image_db_repository: BaseClientImageDbRepository) -> None:
        self.client_image_db_repository = client_image_db_repository

    async def process_image(
        self, multipart_reader: MultipartReader, client_public_uuid: UUID, quality: Optional[tuple[int, int]] = None
    ) -> dict:
        global_logger.info(
            "processing image to %s with quality", str(client_public_uuid), quality, extra={"route": "/", "functionName": "process_image"}
        )

        chunk = await multipart_reader.next()

        if chunk is None:
            raise Exception("chunk is none")

        image_bytearray = bytearray()

        while chunk and not chunk.at_eof():
            data = await chunk.read()
            image_bytearray.extend(data)
            chunk = await chunk.next()

        image = Image.open(BytesIO(image_bytearray))

        if quality is not None:
            original_width, original_height = image.size
            width = int(original_width * quality[0] / 100)
            height = int(original_height * quality[1] / 100)

            image = image.resize(size=(width, height))

        image = image.convert("RGB")

        image_to_bytearray = BytesIO()
        image.save(image_to_bytearray, format="JPEG")
        record = await self.client_image_db_repository.create_client_image_record(
            client_public_uuid=client_public_uuid, image=image_to_bytearray.getvalue()
        )

        return {
            "id": record.id,
            "client_public_uuid": str(record.client_public_uuid),
        }

    async def get_image(self, image_id: int, client_public_uuid: str) -> Response:
        global_logger.info(
            "getting image to %s with id %s", str(client_public_uuid), str(image_id), extra={"route": "/{id}", "functionName": "get_image"}
        )

        record = await self.client_image_db_repository.get_client_image_record(id=image_id)

        if record is None:
            raise ObjectNotFoundError("Image not found")

        if str(record.client_public_uuid) != client_public_uuid:
            raise AccessDeniedError("You have no permission for it")

        return Response(body=BytesIO(record.image), content_type="image/jpeg")
