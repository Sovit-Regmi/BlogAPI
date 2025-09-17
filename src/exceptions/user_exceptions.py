class UserException(Exception):
    """Base exception for user-related errors."""
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)

class UserNotFound(UserException):
    """Exception raised when a user is not found."""
    def __init__(self, user_id: int, message: str = None):
        self.user_id = user_id
        if message is None:
            message = f"User with id {user_id} not found"
        super().__init__(message)

class EmailAlreadyExists(UserException):
    """Exception raised when trying to create a user with an existing email."""
    def __init__(self, email: str, message: str = None):
        self.email = email
        if message is None:
            message = f"User with email {email} already exists"
        super().__init__(message)