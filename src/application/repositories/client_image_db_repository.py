from abc import ABC, abstractmethod
from typing import Optional
from uuid import UUID

from src.enterprise.client_image_entity import ClientImageEntity


class BaseClientImageDbRepository(ABC):
    @abstractmethod
    async def get_client_image_record(self, id: int) -> Optional[ClientImageEntity]:
        ...

    @abstractmethod
    async def create_client_image_record(self, client_public_uuid: UUID, image: bytes) -> ClientImageEntity:
        ...
