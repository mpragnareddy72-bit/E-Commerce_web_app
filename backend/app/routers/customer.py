from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import Customer
from backend.app.schemas.customer import CustomerCreate, CustomerRegisterResponse,  CustomerLogin, TokenResponse, CustomerResponse


from backend.app.utils.security import hash_password, verify_password
from backend.app.utils.jwt import create_access_token
from backend.app.dependencies.auth import get_current_customer

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.post("/register",response_model=CustomerRegisterResponse,status_code=status.HTTP_201_CREATED)
def register_customer(customer: CustomerCreate,db: Session = Depends(get_db)):

    existing_email = (db.query(Customer).filter(Customer.email == customer.email).first())

    if existing_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Email already registered")

    existing_phone = (db.query(Customer).filter(Customer.phone_number == customer.phone_number).first())

    if existing_phone:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Phone number already registered")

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

#CUSTOMER LOGIN ENDPOINT
@router.post("/login",response_model=TokenResponse,status_code=status.HTTP_200_OK)

def login_customer(login_data: CustomerLogin,db: Session = Depends(get_db)):

    customer = (db.query(Customer).filter(or_(Customer.email == login_data.username,
                                            Customer.phone_number == login_data.username)).first())

    if not customer:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid credentials")

    if not verify_password(
        login_data.password,
        customer.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    access_token = create_access_token(
    {
        "sub": str(customer.customer_id)
    }
    )

    return {
    "access_token": access_token,
    "token_type": "bearer"
    }

@router.get(
    "/me",
    response_model=CustomerResponse
)
def get_my_profile(
    current_customer: Customer = Depends(get_current_customer)
):

    return current_customer