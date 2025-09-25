from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from dependencies.user_dependencies import get_user_service
from interfaces import IUserService
from schemas.user import User, UserCreate

router = APIRouter(
    prefix="/user",
    tags=["users"]
)

 # Import the dependency


@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
def create_new_user(user: UserCreate, service: IUserService = Depends(get_user_service)):
    return service.create_user(user)

@router.get("/{user_id}", response_model=User, status_code=status.HTTP_200_OK)
def get_by_id(user_id: int, service: IUserService = Depends(get_user_service)):
    db_user = service.get_by_id(user_id)
    return db_user
    