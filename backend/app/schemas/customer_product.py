from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel,Field
from backend.app.schemas.product_image import ProductImageResponse


class CustomerProductResponse(BaseModel):
    product_id: UUID
    product_name: str
    category_code: str
    brand: str | None = None
    description: str | None = None
    mrp: Decimal
    price: Decimal
    quantity: Decimal
    unit: str
    stock_quantity: int
    availability: str
    images: list[ProductImageResponse] = []

    model_config = {
        "from_attributes": True
    }

#THIS CLASS IS FOR FRONT END VISIBILITY
class CustomerProductListResponse(BaseModel):
    products: list[CustomerProductResponse]
    current_page: int
    limit: int
    total_products: int
    total_pages: int