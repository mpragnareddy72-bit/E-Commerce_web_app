from sqlalchemy.orm import Session
from backend.app.schemas.shipment import ShipmentRead
from backend.app.models import Shipment,Orders,Customer
from backend.app.dependencies.auth import get_current_customer
from backend.app.database import get_db
from fastapi import APIRouter,Depends,HTTPException,status
from uuid import UUID
from datetime import datetime, timezone

router = APIRouter(prefix="/customer", tags= ["customer shipment"])

@router.get("/shipment/{order_id}",response_model=ShipmentRead,status_code= status.HTTP_200_OK)
def get_shipment_details(
        order_id : UUID,
        db : Session = Depends(get_db),
        current_customer : Customer = Depends(get_current_customer)
):
    shipment = db.query(Shipment).join(Orders,Orders.order_id == Shipment.order_id).filter(Shipment.order_id == order_id,
           Orders.customer_id == current_customer.customer_id).first()
    if not shipment:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail= "Shipment not found for this order")


    return shipment