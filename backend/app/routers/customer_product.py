from uuid import UUID 
from typing import Optional 
 
from fastapi import APIRouter, Depends, HTTPException, status 
from sqlalchemy.orm import Session 
 
from backend.app.database import get_db 
from backend.app.models import Product 
 
router = APIRouter( 
    prefix="/customer/products", 
    tags=["Customer Products"] 
) 
 
 
@router.get("/", status_code=status.HTTP_200_OK) 
def get_products( 
    search: Optional[str] = None, 
    category: Optional[str] = None, 
    page: int = 1, #here we are doing pagination for the products at first customers only see 10 products so that database loads cannot be slowed and then if the customer wants to see more products then he can click on the next button and then he can see the next 10 products and so on 
    limit: int = 10, 
    db: Session = Depends(get_db) 
): 
    query = db.query(Product) 
 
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
    offset = (page - 1) * limit 
 
    products = query.offset(offset).limit(limit).all() 
 
    return products 
 
 
@router.get("/{product_id}", status_code=status.HTTP_200_OK) 
def get_product( 
    product_id: UUID, 
    db: Session = Depends(get_db) 
): 
    product = ( 
        db.query(Product) 
        .filter(Product.product_id == product_id) 
        .first() 
    ) 
 
    if not product: 
        raise HTTPException( 
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Product not found" 
        ) 
 
    return product