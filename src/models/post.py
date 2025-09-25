from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text

from database import Base


class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer,ForeignKey('users.id',on_delete = "CASCADE"), index=True,nullable=False)    # if we delete user, all his posts will be deleted db level referential integrity  
    title = Column(String(255), nullable=False)
    slug = Column(String(255), unique=True, nullable=False, index=True)
    content = Column(Text, nullable=False)
    published = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # doesnot create columns, just for orm level relationship e.g post.author

    # author = relationship("User", back_populates="posts")
    # comments = relationship("Comment", back_populates="post", cascade="all, delete")
    # likes = relationship("Like", back_populates="post", cascade="all, delete")
    # tags = relationship("Tag", secondary=post_tags, back_populates="posts")
    
