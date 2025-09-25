from sqlalchemy.orm import Session

from interfaces import IPostRepository
from models.post import Post
from schemas.post import PostCreate


class PostRepository(IPostRepository):
    def __init__(self,db: Session):
        self.db = db

    def create_post(self,post: PostCreate):
    
        db_post = Post(**post.dict()) 

        self.db.add(db_post)
        self.db.commit()
        self.db.refresh(db_post)
        return db_post

    def get_post(self,post_id: int):
        return self.db.query(Post).filter(Post.id == post_id).first()


