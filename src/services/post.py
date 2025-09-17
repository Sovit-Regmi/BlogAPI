from sqlalchemy.orm import Session

from exceptions.post_exceptions import PostNotFound
from repositories import post_repository
from schemas.post import Post, PostCreate


def create_post(db: Session, post: PostCreate) -> Post:
    post = post_repository.create_post(db, post)
    return post 

def get_post(db: Session, post_id: int) -> Post | None:
    post = post_repository.get_post(db, post_id)
    if not post:
        raise PostNotFound(post_id)
    return post
