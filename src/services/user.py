from sqlalchemy.orm import Session

from exceptions.user_exceptions import (
    EmailAlreadyExists,
    UsernameAlreadyExists,
    UserNotFound,
)
from interfaces import IHashingService, IUserRepository
from repositories.user_repository import UserRepository
from schemas.user import User, UserCreate


class UserService:
    def __init__(self, repository: IUserRepository, password_service: IHashingService):
        self.user_repository = repository
        self.password_service = password_service

    def create_user(self,user: UserCreate) -> User:
        if self.user_repository.get_user_by_email(user.email):
            raise EmailAlreadyExists(user.email)
        if self.user_repository.get_user_by_username(user.username):
            raise UsernameAlreadyExists(user.username)
        user = user.dict()
        user["password"] = self.password_service.hash_password(user["password"])
        user = UserCreate(**user)
        
        user = self.user_repository.create_user(user)
        return user 

    def get_by_id(self,user_id: int) -> User | None:
        user = self.user_repository.get_user_by_id(user_id)
        if not user:
            raise UserNotFound(user_id)
        return user

    def get_by_email(self,email: str) -> User | None:
        user =  self.user_repository.get_user_by_email(email)
        if not user:
            raise UserNotFound(email)
        return user

