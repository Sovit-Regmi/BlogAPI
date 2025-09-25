
from fastapi import Depends
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from database import get_db
from repositories.user_repository import UserRepository
from services.security import BcryptHashingService
from services.user import UserService

_pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_service() -> BcryptHashingService:
    return BcryptHashingService(_pwd_context)

def get_user_service(
    db: Session = Depends(get_db),
    password_service: BcryptHashingService = Depends(get_password_service)
) -> UserService:
    repository = UserRepository(db)
    return UserService(repository, password_service)