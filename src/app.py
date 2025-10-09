from aiohttp.web import Application

from src.dependencies import set_up_dependencies
from src.infrastructure.api.http.main_route import get_image_handler, get_logs_handler, save_image_handler
from src.infrastructure.api.middleware.auth_middleware import auth_middleware
from src.infrastructure.api.middleware.exceptions_handler_middleware import exception_handler_middleware


async def assemble_app() -> Application:
    app = Application(middlewares=[auth_middleware, exception_handler_middleware])

    await set_up_dependencies(app=app)

    app.router.add_post("/", save_image_handler)
    app.router.add_get("/{id}", get_image_handler)
    app.router.add_get("/logs", get_logs_handler)

    return app
