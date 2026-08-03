from pydantic import BaseModel, EmailStr, Field,field_validator


class AdminCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr

    phone_number: str = Field(
        ...,
        pattern=r"^[0-9]{10}$"
    )

    password: str = Field(
        ...,
        min_length=8,
        max_length=128
    )

    role: str = "ADMIN"

    @field_validator("password")
    @classmethod
    def validate_password(cls, value):
        if not any(c.isupper() for c in value):
            raise ValueError("Password must contain an uppercase letter")

        if not any(c.islower() for c in value):
            raise ValueError("Password must contain a lowercase letter")

        if not any(c.isdigit() for c in value):
            raise ValueError("Password must contain a number")

        return value

class AdminLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    
class AdminResponse(BaseModel):
    admin_id: str
    first_name: str
    last_name: str
    email: EmailStr
    phone_number: str
    role: str

    class Config:
        from_attributes = True