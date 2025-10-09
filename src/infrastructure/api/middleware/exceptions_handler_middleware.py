from typing import Callable

from aiohttp.web import Request, middleware
from aiohttp.web_response import json_response

from src.application.exceptions import AccessDeniedError, ObjectNotFoundError
from src.logging import global_logger


@middleware
async def exception_handler_middleware(request: Request, handler: Callable) -> ...:
    try:
        return await handler(request)
    except Exception as err:
        global_logger.exception(
            "exception_handler_middleware caught exception", extra={"route": None, "functionName": "exception_handler_middleware"}
        )
        if isinstance(err, AccessDeniedError):
            return json_response(data={"msg": str(err), "code": "access_denied"}, status=403)
        elif isinstance(err, ObjectNotFoundError):
            return json_response(data={"msg": str(err), "code": "object_not_found"}, status=404)
        return json_response(data={"msg": "internal server error", "code": "internal_server_error"}, status=500)
