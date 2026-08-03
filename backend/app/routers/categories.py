from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import ProductCategory
from backend.app.schemas.categories import CategoryCreate, CategoryUpdate

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_category(
    category_data: CategoryCreate,
    db: Session = Depends(get_db)
):
    # Check if category already exists
    existing_category = (
        db.query(ProductCategory)
        .filter(ProductCategory.category_name == category_data.category_name)
        .first()
    )

    if existing_category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category already exists"
        )

    # Generate category code (CAT001, CAT002, ...)
    last_category = (
        db.query(ProductCategory)
        .order_by(ProductCategory.category_code.desc())
        .first()
    )

    if last_category:
        last_num = int(last_category.category_code[3:])
        new_category_code = f"CAT{last_num + 1:03d}"
    else:
        new_category_code = "CAT001"

    # Create category
    category = ProductCategory(
        category_code=new_category_code,
        category_name=category_data.category_name,
        description=category_data.description,
        image_url=category_data.image_url
    )

    db.add(category)
    db.commit()
    db.refresh(category)

    return {
        "message": "Category created successfully",
        "category_code": category.category_code,
        "category_name": category.category_name
    }


@router.put("/{category_code}")
def update_category(
    category_code: str,
    category_data: CategoryUpdate,
    db: Session = Depends(get_db)
):
    category = (
        db.query(ProductCategory)
        .filter(ProductCategory.category_code == category_code)
        .first()
    )

    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    # Check duplicate category name
    if category_data.category_name:
        existing_category = (
            db.query(ProductCategory)
            .filter(
                ProductCategory.category_name == category_data.category_name,
                ProductCategory.category_code != category_code
            )
            .first()
        )

        if existing_category:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Category name already exists"
            )

    update_data = category_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(category, field, value)

    db.commit()
    db.refresh(category)

    return {
        "message": "Category updated successfully",
        "category_code": category.category_code,
        "category_name": category.category_name
    }


@router.delete("/{category_code}")
def delete_category(
    category_code: str,
    db: Session = Depends(get_db)
):
    category = (
        db.query(ProductCategory)
        .filter(ProductCategory.category_code == category_code)
        .first()
    )

    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    # Prevent deleting category that contains products
    if category.products:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete category with existing products"
        )

    db.delete(category)
    db.commit()

    return {
        "message": "Category deleted successfully"
    }