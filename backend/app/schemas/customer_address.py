from pydantic import BaseModel, Field
from uuid import UUID

class CustomerAddressCreate(BaseModel):
    address_type: str = Field(..., max_length=20)
    house_no: str = Field(..., max_length=50)
    street: str = Field(..., max_length=100)
    area: str = Field(..., max_length=100)
    landmark: str | None = Field(None, max_length=100)
    city: str = Field(..., max_length=50)
    state: str = Field(..., max_length=50)
    pincode: str = Field(..., min_length=6, max_length=6, pattern=r"^\d{6}$")
    is_default: bool = False

class CustomerAddressResponse(BaseModel):
    address_id: UUID
    message: str

class CustomerAddressUpdate(BaseModel):
    address_type: str | None = Field(None, max_length=20)
    house_no: str | None = Field(None, max_length=50)
    street: str | None = Field(None, max_length=100)
    area: str | None = Field(None, max_length=100)
    landmark: str | None = Field(None, max_length=100)
    city: str | None = Field(None, max_length=50)
    state: str | None = Field(None, max_length=50)
    pincode: str | None = Field(None, min_length=6, max_length=6, pattern=r"^\d{6}$")
    is_default: bool | None = None


class CustomerAddressRead(BaseModel):
    address_id: UUID
    customer_id: UUID
    address_type: str
    house_no: str
    street: str
    area: str
    landmark: str | None
    city: str
    state: str
    pincode: str
    is_default: bool

    model_config = {
    "from_attributes": True
    }

class DeleteAddressResponse(BaseModel):
    message: str
    

    