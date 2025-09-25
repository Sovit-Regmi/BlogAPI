from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Integer, String

from database import Base


class User(Base):
    __tablename__="users"
    username = Column(String(50),unique=True) #already indexed if unique is true
    id = Column(Integer,primary_key=True,index=True) #already indexed as primary key
    email = Column(String,unique=True,nullable=False)
    password = Column(String(255),nullable=False)
    created_at = Column(DateTime,default=datetime.utcnow)
    updated_at = Column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)
    is_active = Column(Boolean,default=False)
    verification_code = Column(String(100),nullable=True)
    verification_code_expiry = Column(DateTime,nullable=True)
    


    
    
    


