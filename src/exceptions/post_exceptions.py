class PostException(Exception):
    """Base class for all post related exceptions"""
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)

class PostNotFound(PostException):
    """Exception raised when a post is not found"""
    def __init__(self, post_id: int,message:str=None):
        self.post_id = post_id
        if message is None:
            message = f"Post with id {post_id} not found"
        super().__init__(message)

class PostAlreadyExists(PostException):
    """Raised when trying to create a post with an existing ID"""
    def __init__(self, post_id: int,message:str=None):
        self.post_id = post_id
        if message is None:
            message = f"Post with id {post_id} already exists"

        super().__init__(message)