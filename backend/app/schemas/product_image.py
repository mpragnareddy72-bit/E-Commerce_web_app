from pydantic import BaseModel


class ProductImageCreate(BaseModel):
    is_primary: bool = False


class ProductImageResponse(BaseModel):
    image_id: str
    product_id: str
    image_url: str
    is_primary: bool
    is_active: bool