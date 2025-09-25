from pydantic import BaseModel, EmailStr, Field, field_validator


class UserBase(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr

class UserCreate(UserBase):
    password: str
    # Example validator for password strength
    @field_validator('password')
    def validate_password(cls, value):
        if len(value) < 8:
            raise ValueError('Password must be at least 8 characters long')
        if (not any(c.islower() for c in value) or
            not any(c.isupper() for c in value) or
            not any(c.isdigit() for c in value) or
            not any(c in '!@#$%^&*()-_=+[]{}|;:,.<>?/' for c in value)):
            raise ValueError('Password must contain at least one uppercase letter, one lowercase letter, one digit, and one special character')
        return value


class User(UserBase):
    id: int
    is_active: bool

    model_config = {
        "from_attributes": True
    }
