from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Customer
from app.schemas.customer import CustomerCreate
from app.utils.security import hash_password

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.post("/register")
def register_customer(
    customer: CustomerCreate,
    db: Session = Depends(get_db)
):
    existing_email = (
        db.query(Customer)
        .filter(Customer.email == customer.email)
        .first()
    )

    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    existing_phone = (
        db.query(Customer)
        .filter(Customer.phone_number == customer.phone_number)
        .first()
    )

    if existing_phone:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Phone number already registered"
        )

    new_customer = Customer(
        first_name=customer.first_name,
        last_name=customer.last_name,
        email=customer.email,
        phone_number=customer.phone_number,
        password_hash=hash_password(customer.password)
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return {
        "message": "Customer registered successfully",
        "customer_id": str(new_customer.customer_id)
    }