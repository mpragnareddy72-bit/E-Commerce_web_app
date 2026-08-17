from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import Product, ProductCategory,Admin
from backend.app.schemas.products import ProductCreate, ProductUpdate,ProductResponse
from backend.app.utils.dependenciesadmin import get_current_admin

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post("/", response_model=ProductResponse,status_code=status.HTTP_201_CREATED)
def create_product(
    product_data: ProductCreate,
    current_admin : Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    # Check category exists
    category = (
        db.query(ProductCategory)
        .filter(
            ProductCategory.category_code == product_data.category_code
        )
        .first()
    )

    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    # Validate pricing
    if product_data.price > product_data.mrp:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Price cannot be greater than MRP"
        )

    # Validate stock
    if product_data.stock_quantity < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Stock quantity cannot be negative"
        )

        # Check if product already exists
    existing_product = (
        db.query(Product)
        .filter(
            Product.product_name == product_data.product_name,
            Product.category_code == product_data.category_code,
            Product.brand == product_data.brand
        )
        .first()
    )

    if existing_product:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Product already exists"
        )

    product = Product(
        product_name=product_data.product_name,
        category_code=product_data.category_code,
        brand=product_data.brand,
        description=product_data.description,
        mrp=product_data.mrp,
        price=product_data.price,
        quantity=product_data.quantity,
        unit=product_data.unit,
        stock_quantity=product_data.stock_quantity
    )

    db.add(product)
    db.commit()
    db.refresh(product)

    return product


@router.put("/{product_id}",response_model=ProductResponse,status_code=status.HTTP_200_OK)
def update_product(
    product_id: UUID,
    product_data: ProductUpdate,
    current_admin : Admin = Depends(get_current_admin),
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

    # Validate category if being changed
    if product_data.category_code:
        category = (
            db.query(ProductCategory)
            .filter(
                ProductCategory.category_code == product_data.category_code
            )
            .first()
        )

        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )

    # Validate price and MRP
    new_price = (
        product_data.price
        if product_data.price is not None
        else product.price
    )

    new_mrp = (
        product_data.mrp
        if product_data.mrp is not None
        else product.mrp
    )

    if new_price > new_mrp:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Price cannot be greater than MRP"
        )

    # Validate stock quantity
    if (
        product_data.stock_quantity is not None
        and product_data.stock_quantity < 0
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Stock quantity cannot be negative"
        )

    update_data = product_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)

    return product


@router.delete("/{product_id}",status_code=status.HTTP_200_OK)
def delete_product(
    product_id: UUID,
    current_admin : Admin = Depends(get_current_admin),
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

    db.delete(product)
    db.commit()

    return {
        "message": "Product deleted successfully"
    }

#getting all the products
@router.get(
    "/",
    response_model=list[ProductResponse],
    status_code=status.HTTP_200_OK
)
def get_products(
    current_admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    products = (
        db.query(Product)
        .order_by(Product.created_at.desc())
        .all()
    )

    return products

#getting single products

@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    status_code=status.HTTP_200_OK
)
def get_product(
    product_id: UUID,
    current_admin: Admin = Depends(get_current_admin),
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