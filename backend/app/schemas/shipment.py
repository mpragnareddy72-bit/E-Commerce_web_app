from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional

class Shipmentcreate(BaseModel):
    order_id :  UUID
    courier_name : str
    tracking_number: str

class Shipmentupdate(BaseModel):
    shipment_status : str

class ShipmentUpdateResponse(BaseModel):
    message : str
    

class ShipmentRead(BaseModel):
    shipment_id : UUID
    order_id : UUID
    courier_name : str
    tracking_number : str
    shipment_status : str
    shipped_at : datetime
    delivered_at : Optional[datetime]
    model_config = {
        "from_attributes" : True
    }