from aiohttp.web import Application

from src.application.interactors.client_image import ClientImageInteractor
from src.infrastructure.repositories.client_image_db_repository import ClientImageDbRepository


async def set_up_dependencies(app: Application) -> None:
    dependencies = {}

    dependencies["client_image_db_repository"] = ClientImageDbRepository()
    dependencies["client_image_interactor"] = ClientImageInteractor(client_image_db_repository=dependencies["client_image_db_repository"])

    app["dependencies"] = dependencies
