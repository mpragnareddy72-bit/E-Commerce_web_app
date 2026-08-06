from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID 

from backend.app.database import get_db
from backend.app.models import Customer, CustomerAddress
from backend.app.schemas.customer_address import CustomerAddressCreate, CustomerAddressUpdate,CustomerAddressResponse,CustomerAddressRead, DeleteAddressResponse


from backend.app.dependencies.auth import get_current_customer

router = APIRouter(
    prefix="/customer-address",
    tags=["Customer Address"]
)

@router.post("/", response_model=CustomerAddressResponse, status_code=status.HTTP_201_CREATED)
def create_customer_address(
    address_data: CustomerAddressCreate,
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
    new_address = CustomerAddress(
        customer_id=current_customer.customer_id,
        address_type=address_data.address_type,
        house_no=address_data.house_no,
        street=address_data.street,
        area=address_data.area,
        landmark=address_data.landmark,
        city=address_data.city,
        state=address_data.state,
        pincode=address_data.pincode,
        is_default=address_data.is_default,
        
    )
    if address_data.is_default:
            # Set all other addresses of the customer to is_default=False
            db.query(CustomerAddress).filter(
                CustomerAddress.customer_id == current_customer.customer_id,
                
            ).update({"is_default": False})

    db.add(new_address)
    db.commit()
    db.refresh(new_address)

    return CustomerAddressResponse(
    address_id=new_address.address_id,
    message="Address added successfully"
    )

@router.get("/", response_model=list[CustomerAddressRead], status_code=status.HTTP_200_OK)
def get_customer_addresses(
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
    addresses = (
        db.query(CustomerAddress)
        .filter(CustomerAddress.customer_id == current_customer.customer_id)
        .all()
    )

    return addresses

@router.get("/{address_id}", response_model=CustomerAddressRead, status_code=status.HTTP_200_OK)
def get_customer_address(
    address_id: UUID,
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
    address = (
        db.query(CustomerAddress)
        .filter(
            CustomerAddress.address_id == address_id,
            CustomerAddress.customer_id == current_customer.customer_id
        )
        .first()
    )

    if not address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found"
        )

    return address

@router.put("/{address_id}", response_model=CustomerAddressRead, status_code=status.HTTP_200_OK)
def update_customer_address( 
    address_id: UUID,
    address_data: CustomerAddressUpdate,
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
    address = (
        db.query(CustomerAddress)
        .filter(
            CustomerAddress.address_id == address_id,
            CustomerAddress.customer_id == current_customer.customer_id
        )
        .first()
    )

    if not address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found"
        )

    

    

    if address_data.is_default is True:
        # Set all other addresses of the customer to is_default=False
        db.query(CustomerAddress).filter(
            CustomerAddress.customer_id == current_customer.customer_id,
            CustomerAddress.address_id != address.address_id
        ).update({"is_default": False})
    for field, value in address_data.model_dump(exclude_unset=True).items():
        setattr(address, field, value)

    db.commit()
    db.refresh(address)

    return CustomerAddressRead(
        address_id=address.address_id,
        customer_id=address.customer_id,
        address_type=address.address_type,
        house_no=address.house_no,
        street=address.street,
        area=address.area,
        landmark=address.landmark,
        city=address.city,
        state=address.state,
        pincode=address.pincode,
        is_default=address.is_default
    )

@router.delete("/{address_id}", response_model=DeleteAddressResponse, status_code=status.HTTP_200_OK)
def delete_customer_address(    
    
    address_id: UUID,
    db: Session = Depends(get_db),
    current_customer: Customer = Depends(get_current_customer)
):
    address = (
        db.query(CustomerAddress)
        .filter(
            CustomerAddress.address_id == address_id,
            CustomerAddress.customer_id == current_customer.customer_id
        )
        .first()
    )

    if not address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found"
        )

    db.delete(address)
    db.commit()

    return DeleteAddressResponse(
        message="Address deleted successfully"
    )