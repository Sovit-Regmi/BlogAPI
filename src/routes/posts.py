from fastapi import APIRouter, Depends, HTTPException, status

from dependencies.post_dependencies import get_post_service
from interfaces import IPostService
from repositories.post_repository import PostRepository
from schemas.post import Post, PostCreate

router = APIRouter(
    prefix="/posts",
    tags=["posts"]
)


@router.post("/", response_model=Post, status_code=status.HTTP_201_CREATED)
def create_new_post(post: PostCreate, service:IPostService  = Depends(get_post_service)):
    return service.create_post(post)

@router.get("/{post_id}", response_model=Post)
def read_post(post_id: int, service: IPostService = Depends(get_post_service)):
    db_post = service.get_post(post_id)
    return db_post
    