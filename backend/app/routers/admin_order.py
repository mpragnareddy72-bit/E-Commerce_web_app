from sqlalchemy.orm import Session
from fastapi import APIRouter,Depends,HTTPException,status
from backend.app.database import get_db
from backend.app.models import Orders, OrderItem, Payment,Admin
from backend.app.schemas.admin_order import AdminOrderList,AdminItemOrderRead,AdminOrderDetail,AdminOrderUpdate,AdminOrderStatusResponse
from uuid import UUID
from backend.app.dependencies.auth import get_current_customer,get_current_admin
from backend.app.database import get_db

router = APIRouter(prefix="/orders", tags= ["Admin orders"])

# GET ALL CONFIRMED ORDERS
@router.get("/",response_model=list[AdminOrderList], status_code= status.HTTP_200_OK)
def get_orders(db : Session = Depends(get_db),
      current_admin : Admin = Depends(get_current_admin)        
):
    orders = db.query(Orders).filter(Orders.order_status == "CONFIRMED").all()

    if not orders:
          raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="orders not found")

    return orders


# GET SINGLE ORDER DETAILS
@router.get("/{order_id}",response_model=AdminOrderDetail, status_code=status.HTTP_200_OK)
def get_order_details(
     order_id : UUID,
    db : Session = Depends(get_db),
    current_admin : Admin = Depends(get_current_admin),
                      ):
    order = db.query(Orders).filter(Orders.order_id ==order_id).first()

    if not order:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="order item not found")

    # Find all items belonging to this order
    order_items = (
        db.query(OrderItem)
        .filter(OrderItem.order_id == order_id)
        .all()
    )

    items = []

    for item in order_items:
        items.append(
            AdminItemOrderRead(
                product_name=item.product_name,
                quantity=item.quantity,
                price=float(item.price_at_purchase)
            )
        )

    return AdminOrderDetail(
        order_id=order.order_id,
        payment_status=order.payment_status,
        order_status=order.order_status,
        customer_id=order.customer_id,
        total_amount=float(order.total_amount),
        created_at=order.created_at,
        items=items
    )


# UPDATE ORDER STATUS
@router.put("/{order_id}",response_model=AdminOrderStatusResponse, status_code=status.HTTP_200_OK)
def order_status_update(order_id : UUID,
                        update_status : AdminOrderUpdate,
                        db : Session = Depends(get_db),
                        current_admin : Admin = Depends(get_current_admin)
     ):
    order = db.query(Orders).filter(Orders.order_id == order_id).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
     
    order.order_status = update_status.order_status.value

    db.commit()
    db.refresh(order)

    return order



    