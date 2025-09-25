from passlib.context import CryptContext

from interfaces import IHashingService


class BcryptHashingService(IHashingService):
    def __init__(self,context: CryptContext):
        self.pwd_context = context

    def hash_password(self, password: str) -> str:
        # Implement bcrypt hashing logic here
        return self.pwd_context.hash(password)

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        # Implement bcrypt password verification logic here
        return self.pwd_context.verify(plain_password, hashed_password)

        