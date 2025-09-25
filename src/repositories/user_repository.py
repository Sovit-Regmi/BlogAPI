from sqlalchemy.orm import Session

from interfaces import IUserRepository
from models.user import User
from schemas.user import UserCreate


class UserRepository(IUserRepository):
    def __init__(self,db: Session):
        self.db = db

    def create_user(self,user: UserCreate):
        db_user = User(**user.dict())
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def get_user_by_id(self,user_id: int):
        return self.db.query(User).filter(User.id == user_id).first()

    def get_user_by_email(self,email: str):
        return self.db.query(User).filter(User.email == email).first()

    def get_user_by_username(self,username: str):
        return self.db.query(User).filter(User.username == username).first()

