from sqlalchemy.orm import Session
from backend.app.schemas.shipment import Shipmentcreate,ShipmentRead,Shipmentupdate,ShipmentUpdateResponse
from backend.app.models import Shipment,Orders,Admin
from backend.app.dependencies.auth import get_current_admin
from backend.app.database import get_db
from fastapi import APIRouter,Depends,HTTPException,status
from uuid import UUID
from datetime import datetime, timezone

router = APIRouter(prefix= "/admin", tags= ["shipment"])

@router.post("/shipment",response_model=ShipmentRead, status_code= status.HTTP_201_CREATED)

def shipment_create(
    shipment : Shipmentcreate,
    db : Session = Depends(get_db),
    current_admin : Admin = Depends(get_current_admin)
):
   #verifying the order 
   order = db.query(Orders).filter(
    Orders.order_id == shipment.order_id
).first()

   if not order: 
      raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail="order not found")

   if order.order_status != "PACKED":
      raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="order not yet packed")
   
   existing_shipment = db.query(Shipment).filter(Shipment.order_id == shipment.order_id).first()

   if existing_shipment:
      raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST,detail="shipment already exists")

   
   new_shipment = Shipment(
       order_id = shipment.order_id,
       courier_name = shipment.courier_name,
       tracking_number = shipment.tracking_number

    )
   order.order_status = "SHIPPED"

   db.add(new_shipment)
   db.commit()
   db.refresh(new_shipment)

   return new_shipment

@router.patch("/shipment/{shipment_id}",response_model = ShipmentUpdateResponse, status_code= status.HTTP_200_OK)

def shipment_update(
   shipment_id : UUID,
   shipment_status : Shipmentupdate,
   db : Session = Depends(get_db),
   current_admin : Admin = Depends(get_current_admin)
):
    shipment = db.query(Shipment).filter(Shipment.shipment_id == shipment_id).first()

    if not shipment:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "shipment id is not found")

    current_status = shipment.shipment_status
    new_status = shipment_status.shipment_status

    allowed_transitions = {
        "PENDING": ["IN_TRANSIT"],
        "IN_TRANSIT": ["OUT_FOR_DELIVERY"],
        "OUT_FOR_DELIVERY": ["DELIVERED"],
        "DELIVERED": []
    }

    if new_status not in allowed_transitions.get(current_status, []):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot change shipment status from {current_status} to {new_status}"
        )

    shipment.shipment_status = new_status

    if new_status == "DELIVERED":
        shipment.delivered_at = datetime.now(timezone.utc)

        order = db.query(Orders).filter(
            Orders.order_id == shipment.order_id
        ).first()

        if order:
            order.order_status = "DELIVERED"

    db.commit()
    db.refresh(shipment)
    return ShipmentUpdateResponse(
        message= "shipment_status updated successfully"
    )
    
@router.get("/shipment/{shipment_id}",response_model= ShipmentRead, status_code=status.HTTP_200_OK)
def get_shipment_details(shipment_id :UUID,
                db : Session = Depends(get_db),
                current_admin : Admin = Depends(get_current_admin)
    ):
    shipment = (
               db.query(Shipment)
              .filter(
                  Shipment.shipment_id== shipment_id
              )
              .first()
          )
      
    if not shipment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="shipment not found")
      
    return shipment 


