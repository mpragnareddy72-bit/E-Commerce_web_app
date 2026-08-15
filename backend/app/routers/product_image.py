import os
import shutil
import uuid
from uuid import UUID

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import Product, ProductImage,Admin
from backend.app.schemas.product_image import ProductImageResponse
from backend.app.utils.dependenciesadmin import get_current_admin

router = APIRouter(
    prefix="/product-images",
    tags=["Product Images"]
)

UPLOAD_FOLDER = "uploads/products"


@router.post("/{product_id}",response_model=ProductImageResponse,status_code=status.HTTP_201_CREATED)
async def upload_product_image(
    product_id: UUID,
    file: UploadFile = File(...),
    is_primary: bool = Form(False),
    current_admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    # Check product exists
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

    # Validate file extension
    allowed_extensions = {"jpg", "jpeg", "png", "webp"}

    extension = file.filename.split(".")[-1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only jpg, jpeg, png and webp files are allowed"
        )

    # Create uploads folder if it doesn't exist
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    # Generate unique filename
    unique_filename = f"{uuid.uuid4()}.{extension}"

    file_path = os.path.join(
        UPLOAD_FOLDER,
        unique_filename
    )

    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    # If new image is primary, remove primary from existing images
    if is_primary:
        (
            db.query(ProductImage)
            .filter(ProductImage.product_id == product_id)
            .update({"is_primary": False})
        )

    image = ProductImage(
        product_id=product_id,
        image_url=file_path,
        is_primary=is_primary
    )

    db.add(image)
    db.commit()
    db.refresh(image)

    return image


@router.get("/{product_id}",response_model=list[ProductImageResponse],status_code=status.HTTP_200_OK)
def get_product_images(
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

    return product.images


@router.delete("/{image_id}",status_code=status.HTTP_200_OK)
def delete_product_image(
    image_id: UUID,
    current_admin : Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    image = (
        db.query(ProductImage)
        .filter(ProductImage.image_id == image_id)
        .first()
    )

    if not image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found"
        )

    # Delete physical file
    if os.path.exists(image.image_url):
        os.remove(image.image_url)

    db.delete(image)
    db.commit()

    return {
        "message": "Image deleted successfully"
    }