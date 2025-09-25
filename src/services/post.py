from sqlalchemy.orm import Session

from exceptions.post_exceptions import PostNotFound
from interfaces import IPostRepository, IPostService
from repositories.post_repository import PostRepository
from schemas.post import Post, PostCreate


class PostService(IPostService):    
    def __init__(self, repository: IPostRepository):
        self.post_repository = repository

    def create_post(self,post: PostCreate) -> Post:
        post = self.post_repository.create_post(post)
        return post 

    def get_post(self, post_id: int) -> Post | None:
        post = self.post_repository.get_post(post_id)
        if not post:
            raise PostNotFound(post_id)
        return post

        