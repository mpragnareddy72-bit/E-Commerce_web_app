from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from enum import Enum

class AdminOrderList(BaseModel):
    order_id : UUID
    payment_status : str
    order_status : str
    total_amount : float
    created_at : datetime
    model_config = {
            "from_attributes": True
        }

class AdminItemOrderRead(BaseModel):
    product_name: str
    quantity: int
    price: float


class AdminOrderDetail(BaseModel):
    order_id : UUID
    payment_status : str
    order_status : str
    customer_id : UUID
    total_amount : float
    created_at : datetime
    items: list[AdminItemOrderRead]


class OrderStatus(str, Enum): #for changing the ORDERstatus to packed,shipped,
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    PACKED = "PACKED"
    SHIPPED = "SHIPPED"
    OUT_FOR_DELIVERY = "OUT_FOR_DELIVERY"
    DELIVERED = "DELIVERED"
    CANCELLED = "CANCELLED"
    

class AdminOrderUpdate(BaseModel):
    order_status: OrderStatus

class AdminOrderStatusResponse(BaseModel):
    order_id: UUID
    order_status: str

    model_config = {
        "from_attributes": True
    }
