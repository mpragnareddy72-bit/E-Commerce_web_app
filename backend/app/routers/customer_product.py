from uuid import UUID
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session,joinedload

from backend.app.database import get_db
from backend.app.models import Product
from backend.app.schemas.customer_product import CustomerProductResponse,CustomerProductListResponse
from math import ceil

router = APIRouter(
    prefix="/customer/products",
    tags=["Customer Products"]
)


@router.get("/",response_model=CustomerProductListResponse,status_code=status.HTTP_200_OK)
def get_products(
    search: Optional[str] = None,
    category: Optional[str] = None,
    page: int = 1, #here we are doing pagination for the products at first customers only see 10 products so that database loads cannot be slowed and then if the customer wants to see more products then he can click on the next button and then he can see the next 10 products and so on
    limit: int = 10,
    db: Session = Depends(get_db)
):
    # Validate pagination
    if page < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Page must be greater than or equal to 1"
        )

    if limit < 1 or limit > 100:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Limit must be between 1 and 100"
        )
    #"When you fetch the Product, also fetch its related images at the same time." this is the use of joinedload
    query =( db.query(Product).options(joinedload(Product.images)))
    

    # Search by product name
    if search:
        query = query.filter(
            Product.product_name.ilike(f"%{search}%")
        )

    # Filter by category code
    if category:
        query = query.filter(
            Product.category_code == category
        )
    # Get total number of matching products
    total_products = query.count()

    # Calculate total pages
    total_pages = ceil(total_products / limit) if total_products > 0 else 0

    # Calculate offset
    offset = (page - 1) * limit

    products = query.offset(offset).limit(limit).all()

    return {
        "products": products,
        "current_page": page,
        "limit": limit,
        "total_products": total_products,
        "total_pages": total_pages
    }


#GETTING SINGLE PRODUCT
@router.get("/{product_id}",response_model=CustomerProductResponse,status_code=status.HTTP_200_OK)
def get_product(
    product_id: UUID,
    db: Session = Depends(get_db)
):
    product = (
        db.query(Product).options(joinedload(Product.images))
        .filter(Product.product_id == product_id)
        .first()
    )

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    return product