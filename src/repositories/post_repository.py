from sqlalchemy.orm import Session

from models.post import Post
from schemas.post import PostCreate


def create_post(db: Session  , post: PostCreate):
  
    db_post = Post(**post.dict()) 

    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

def get_post(db: Session, post_id: int):
    return db.query(Post).filter(Post.id == post_id).first()


