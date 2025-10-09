from typing import Optional
from uuid import UUID

from asyncpg import Connection, connect

from src.application.repositories.client_image_db_repository import BaseClientImageDbRepository
from src.config.postgres_settings import postgres_settings
from src.enterprise.client_image_entity import ClientImageEntity


class ClientImageDbRepository(BaseClientImageDbRepository):
    async def __get_connection(self) -> Connection:
        return await connect(
            user=postgres_settings.USERNAME,
            password=postgres_settings.PASSWORD,
            database=postgres_settings.DB_NAME,
            host=postgres_settings.HOST,
        )

    async def get_client_image_record(self, id: int) -> Optional[ClientImageEntity]:
        conn = await self.__get_connection()

        async with conn.transaction():
            row = await conn.fetchrow("select id, client_public_uuid, image from client_images where id = $1", id)

        await conn.close()

        if row is None:
            return None

        return ClientImageEntity(id=row["id"], client_public_uuid=row["client_public_uuid"], image=row["image"])

    async def create_client_image_record(self, client_public_uuid: UUID, image: bytes) -> ClientImageEntity:
        conn = await self.__get_connection()

        async with conn.transaction():
            row = await conn.fetchrow(
                "insert into client_images(client_public_uuid, image) values ($1, $2) returning id, client_public_uuid, image",
                str(client_public_uuid),
                image,
            )

        await conn.close()

        if row is None:
            raise Exception("Record not created") # noqa: TRY003, TRY002

        return ClientImageEntity(id=row["id"], client_public_uuid=row["client_public_uuid"], image=row["image"])
