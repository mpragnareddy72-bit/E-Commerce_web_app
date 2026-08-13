from pydantic import BaseModel, EmailStr, Field
from uuid import UUID
from pydantic import field_validator

class CustomerCreate(BaseModel):
    first_name: str = Field(..., max_length=50)
    last_name: str = Field(..., max_length=50)
    email: EmailStr
    phone_number: str = Field(
        ...,
        pattern=r"^[0-9]{10}$"
    )

    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
    )
    @field_validator("password")
    @classmethod
    def validate_password(cls, value):
        if len(value) < 8:
            raise ValueError("Password must be at least 8 characters")

        if not any(c.isupper() for c in value):
            raise ValueError("Password must contain an uppercase letter")

        if not any(c.islower() for c in value):
            raise ValueError("Password must contain a lowercase letter")

        if not any(c.isdigit() for c in value):
            raise ValueError("Password must contain a number")

        special_chars = "!@#$%^&*()-_=+[]{}|;:',.<>?/"

        if not any(c in special_chars for c in value):
            raise ValueError("Password must contain a special character")

        return value

class CustomerLogin(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

class CustomerRegisterResponse(BaseModel):
    message: str
    customer_id: UUID

class CustomerResponse(BaseModel):
    customer_id: UUID
    first_name: str
    last_name: str
    email: EmailStr
    phone_number: str
    status: str
    


    class Config:
        from_attributes = True