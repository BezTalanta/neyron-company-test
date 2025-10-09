from uuid import UUID

from sqlalchemy import LargeBinary
from sqlalchemy.orm import Mapped, declarative_base, mapped_column

BASE = declarative_base()


class ClientImageModel(BASE):
    __tablename__ = "client_images"

    id: Mapped[int] = mapped_column(primary_key=True)
    client_public_uuid: Mapped[UUID] = mapped_column(comment="Гуид клиента", index=True)
    image: Mapped[bytes] = mapped_column(LargeBinary, comment="Картинка")
