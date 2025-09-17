from pydantic import BaseModel


class PostBase(BaseModel):
    title: str
    content: str

class PostCreate(PostBase):
    id: int
 

class Post(PostBase):
    id: int

    model_config = {
        "from_attributes": True
    }