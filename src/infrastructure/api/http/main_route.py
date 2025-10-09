import os
from typing import cast

from aiohttp.web import Request, Response, json_response

from src.application.interactors.client_image import ClientImageInteractor


async def save_image_handler(request: Request) -> Response:
    client_public_uuid = request.auth_payload["sub"]

    query = request.query
    height = query.get("height")
    width = query.get("width")

    quality = None
    if height and width:
        quality = (int(width), int(height))

    reader = await request.multipart()

    interactor = cast(ClientImageInteractor, request.app["dependencies"]["client_image_interactor"])

    response = await interactor.process_image(multipart_reader=reader, client_public_uuid=client_public_uuid, quality=quality)

    return json_response(data=response)


async def get_image_handler(request: Request) -> Response:
    client_public_uuid = request.auth_payload["sub"]

    path = request.path
    _index = path.rfind("/")
    _id = path[_index + 1:]

    interactor = cast(ClientImageInteractor, request.app["dependencies"]["client_image_interactor"])

    return await interactor.get_image(image_id=int(_id), client_public_uuid=client_public_uuid)


async def get_logs_handler(request: Request) -> Response:
    # todo: Дать доступ только руту??

    if not os.path.exists("log.log"):
        return Response()

    with open("log.log", "r") as file:
        return Response(body=file.read())
