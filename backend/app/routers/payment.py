from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, status
from backend.app.database import get_db
from backend.app.models import Orders, Customer,Payment
from backend.app.schemas.payment import  PaymentCreate, PaymentResponse,PaymentStatus,PaymentStatusUpdate,PaymentStatusResponse
from uuid import UUID

from backend.app.dependencies.auth import get_current_customer

router = APIRouter(prefix="/payment", tags=["Payment"])

@router.post("/", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
def create_payment(payment: PaymentCreate,
                   db :Session = Depends(get_db),
                   current_customer : Customer = Depends(get_current_customer)):
    #verifying order id is equal to payment order id are not
    order = (db.query(Orders).filter(Orders.order_id == payment.order_id ,
                                    Orders.customer_id == current_customer.customer_id).first())

    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found" )


    existing_payment = (db.query(Payment).filter(Payment.order_id == payment.order_id ).first())

    if existing_payment:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail= "Payment already done for this order")

    new_payment = Payment(
        
        order_id= payment.order_id,
        payment_method= payment.payment_method,
        payment_status= PaymentStatus.PENDING.value,#Payment started but not completed yet so PENDING, enum object should be coverted to database str so .value
        amount= order.total_amount
        )

    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return new_payment

#updating the payment status ,order status through put 
@router.put("/{payment_id}",response_model=PaymentStatusResponse, status_code=status.HTTP_200_OK)
def update_payment_status(
    payment_id : UUID,
    payment_update : PaymentStatusUpdate, 
    db: Session = Depends(get_db),
    current_customer : Customer = Depends(get_current_customer)
):

    #find payment
    payment = (db.query(Payment).filter(Payment.payment_id == payment_id).first())

    if not payment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="payment not found")

    
    #finding order related 

    order = (db.query(Orders).filter(Orders.order_id == payment.order_id,
                                    Orders.customer_id == current_customer.customer_id).first())

    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail = "order not found")

    #update payment status
    payment.payment_status = payment_update.payment_status.value

    # Update order status based on payment status
    if payment_update.payment_status == PaymentStatus.SUCCESS:
        order.payment_status = "SUCCESS"
        order.order_status = "CONFIRMED"

    elif payment_update.payment_status == PaymentStatus.FAILED:
        order.payment_status = "FAILED"

    db.commit()
    db.refresh(payment)

    return PaymentStatusResponse(
        payment_id=payment.payment_id,
        payment_status=PaymentStatus(payment.payment_status),
        order_status=order.order_status,
        message="Payment status updated successfully"
    )

@router.get("/{payment_id}",response_model=PaymentResponse, status_code= status.HTTP_200_OK)
def get_payment (Payment_id :UUID,
                db : Session = Depends(get_db),
                current_customer : Customer = Depends(get_current_customer)
):
    payment = (
         db.query(Payment)
        .join(Orders, Orders.order_id == Payment.order_id)
        .filter(
            Payment.payment_id == Payment.payment_id,
            Orders.customer_id == current_customer.customer_id
        )
        .first()
    )

    if not payment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="payment not found")

    return payment