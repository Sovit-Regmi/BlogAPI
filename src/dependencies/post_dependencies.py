from fastapi import Depends
from sqlalchemy.orm import Session

from database import get_db
from repositories.post_repository import PostRepository
from services.post import PostService


def get_post_service(db: Session = Depends(get_db)) -> PostService:
    repository = PostRepository(db)
    return PostService(repository)