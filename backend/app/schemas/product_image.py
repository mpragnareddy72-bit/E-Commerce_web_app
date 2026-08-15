from pydantic import BaseModel
from uuid import UUID

class ProductImageResponse(BaseModel):
    image_id: UUID
    product_id: UUID
    image_url: str
    is_primary: bool
    is_active: bool
    model_config ={
        "from_attributes" : True
     }