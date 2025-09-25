from typing import Protocol


class IHashingService(Protocol):
    def hash_password(self, password: str) -> str:
        ...
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        ...

        
class IUserRepository(Protocol):
    def get_user_by_id(self, user_id: int) -> dict | None:
        ...
    
    def create_user(self, user_data: dict) -> dict:
        ...

class IPostRepository(Protocol):
    def get_post_by_id(self, post_id: int) -> dict | None:
        ...
    
    def create_post(self, post_data: dict) -> dict:
        ...


class IEmailService(Protocol):
    def send_email(self, to: str, subject: str, body: str) -> None:
        ...

class ITokenService(Protocol):
    def create_token(self, data: dict, expires_delta: int | None = None) -> str:
        ...
    
    def verify_token(self, token: str) -> dict:
        ...

class IUserService(Protocol):
    def register_user(self, user_data: dict) -> dict:
        ...
    
    def get_user(self, user_id: int) -> dict | None:
        ...

class IPostService(Protocol):
    def create_post(self, post_data: dict) -> dict:
        ...
    
    def get_post(self, post_id: int) -> dict | None:
        ...