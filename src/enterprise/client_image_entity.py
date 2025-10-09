from uuid import UUID


class ClientImageEntity:
    def __init__(self, id: int, client_public_uuid: UUID, image: bytes) -> None:
        self.id = id
        self.client_public_uuid = client_public_uuid
        self.image = image
