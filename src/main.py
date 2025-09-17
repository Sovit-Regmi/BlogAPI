from fastapi import FastAPI

from database import Base, engine
from exceptions.post_exception_handler import register_post_exception_handlers
from exceptions.user_exception_handler import register_user_exception_handlers
from routes import posts, user

# Register all global domain exception handlers


app = FastAPI(title="Enhanced Blog API")


register_user_exception_handlers(app)
register_post_exception_handlers(app)


Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

app.include_router(posts.router)
app.include_router(user.router)