

from uuid import UUID
from pydantic import BaseModel


class CheckoutRequest(BaseModel):
    delivery_address_id: UUID
    order_notes: str | None = None

class CheckoutResponse(BaseModel):
    message: str
    order_id: UUID
    total_amount: float
    order_notes: str | None = None

class OrderItemRead(BaseModel):
    product_id: UUID
    product_name: str
    quantity: int
    price_at_purchase: float
    subtotal: float
    model_config = {
            "from_attributes": True
    }

class OrderRead(BaseModel):
    order_id: UUID
    order_status: str
    total_amount: float

    model_config = {
        "from_attributes": True
    }




