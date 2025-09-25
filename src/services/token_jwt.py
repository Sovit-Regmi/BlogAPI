from interfaces import TokenServiceInterface


class JWTTokenService(TokenServiceInterface):
    def generate_token(self, data: dict) -> str:
        # Implement JWT token generation logic here
        
        return "jwt_token"

    def verify_token(self, token: str) -> dict:
        # Implement JWT token verification logic here
        return {"user_id": 1}

        