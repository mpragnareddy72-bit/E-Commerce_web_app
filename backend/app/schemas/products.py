from decimal import Decimal
from pydantic import BaseModel
from uuid import UUID


class ProductCreate(BaseModel):
    product_name: str
    category_code: str
    brand: str | None = None
    description: str | None = None
    mrp: Decimal
    price: Decimal
    quantity: Decimal
    unit: str
    stock_quantity: int


class ProductUpdate(BaseModel):
    product_name: str | None = None
    category_code: str | None = None
    brand: str | None = None
    description: str | None = None
    mrp: Decimal | None = None
    price: Decimal | None = None
    quantity: Decimal | None = None
    unit: str | None = None
    stock_quantity: int | None = None
    availability: str | None = None

class ProductResponse(BaseModel):
    product_id: UUID
    product_name: str
    category_code: str
    brand: str | None = None
    description: str | None = None
    mrp: Decimal
    price: Decimal
    quantity: Decimal
    unit: str
    stock_quantity: int
    availability: str

    model_config = {
        "from_attributes": True
    }