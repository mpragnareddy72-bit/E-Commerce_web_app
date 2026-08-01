from pydantic import BaseModel, EmailStr, Field

class CustomerCreate(BaseModel):
    first_name: str = Field(..., max_length=50)
    last_name: str = Field(..., max_length=50)
    email: EmailStr
    phone_number: str
    password: str = Field(..., min_length=8)