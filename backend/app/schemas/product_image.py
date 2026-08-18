from pydantic import BaseModel
from uuid import UUID


class ProductImageCreate(BaseModel):
    is_primary: bool = False


class ProductImageResponse(BaseModel):
    image_id: UUID
    product_id: UUID
    image_url: str
    is_primary: bool
    is_active: bool