from sqlalchemy.orm import Session

from exceptions.user_exceptions import UserNotFound
from repositories import user_repository
from schemas.user import User, UserCreate


def create_user(db: Session, post: UserCreate) -> User:
    user = user_repository.create_user(db, post)
    return user 

def get_user(db: Session, user_id: int) -> User | None:
    user = user_repository.get_user(db, user_id)
    if not user:
        raise UserNotFound(user_id)
    return user
