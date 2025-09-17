from fastapi.requests import Request
from fastapi.responses import JSONResponse

from exceptions.post_exceptions import PostAlreadyExists, PostException, PostNotFound

EXCEPTION_STATUS_MAP = {
    PostNotFound: 404,
    PostAlreadyExists: 409,  # Conflict
    PostException: 400,
}

def register_post_exception_handlers(app):
    @app.exception_handler(PostException)
    async def domain_exception_handler(request: Request, exc: PostException):
        status_code = EXCEPTION_STATUS_MAP.get(type(exc), 400)
        return JSONResponse(
            status_code=status_code,
            content={"message": exc.message},
        )