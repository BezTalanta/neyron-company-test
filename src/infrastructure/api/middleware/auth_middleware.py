from typing import Callable

from aiohttp.web import HTTPUnauthorized, Request, middleware
from jwt import ExpiredSignatureError, InvalidSignatureError, decode

from src.config.settings import main_settings


@middleware
async def auth_middleware(request: Request, handler: Callable) -> ...:
    token = request.headers.get("Authorization")

    if token is None:
        return HTTPUnauthorized(reason="Необходим токен в заголовке")

    token = token[len("Bearer "):]

    try:
        payload = decode(jwt=token, key=main_settings.SECRET_FOR_JWT, algorithms=["HS256"])
    except InvalidSignatureError:
        return HTTPUnauthorized(reason="Невалидный токен")
    except ExpiredSignatureError:
        return HTTPUnauthorized(reason="Протухший токен")

    request.auth_payload = payload

    return await handler(request)
