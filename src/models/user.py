from sqlalchemy import Column, Integer, String

from database import Base


class User(Base):
    __tablename__="users"
    username = Column(String,unique=True,index=True)
    id = Column(Integer,primary_key=True,index=True)
    email = Column(String,unique=True)
    password = Column(String)

    
    
    


