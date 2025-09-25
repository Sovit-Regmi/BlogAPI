from fastapi.requests import Request
from fastapi.responses import JSONResponse

from exceptions.user_exceptions import (
    EmailAlreadyExists,
    UserException,
    UsernameAlreadyExists,
    UserNotFound,
)

EXCEPTION_STATUS_MAP = {
    UserNotFound: 404,
    EmailAlreadyExists: 409,  # Conflict
    UsernameAlreadyExists: 409,  # Conflict
    UserException: 400,
}

def register_user_exception_handlers(app):
    @app.exception_handler(UserException)
    async def domain_exception_handler(request: Request, exc: UserException):
        status_code = EXCEPTION_STATUS_MAP.get(type(exc), 400)
        return JSONResponse(
            status_code=status_code,
            content={"messageqw": exc.message},
        )