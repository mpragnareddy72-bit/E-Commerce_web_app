from pydantic import BaseModel
from uuid import UUID
from enum import Enum

class PaymentStatus(str, Enum): #for changing the paymentstatus to pending,success,failed
    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

class PaymentCreate(BaseModel):  #user sends payment details to backend
    order_id: UUID
    payment_method: str
    

class PaymentResponse(BaseModel): #backend sends payment details to user in POST response
    payment_id: UUID
    order_id: UUID
    payment_method: str
    payment_status: PaymentStatus
    amount: float

    model_config = {
        "from_attributes": True
    }


class PaymentStatusResponse(BaseModel): #get response when user sees payment status changes to success ,order status confirmed,message order confirmed
    payment_id: UUID
    payment_status: PaymentStatus
    order_status: str
    message: str

class PaymentStatusUpdate(BaseModel):
    paymentStatus : PaymentStatus
