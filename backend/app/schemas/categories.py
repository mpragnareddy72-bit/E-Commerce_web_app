from pydantic import BaseModel


class CategoryCreate(BaseModel):
    category_name: str
    description: str | None = None
    image_url: str | None = None


class CategoryUpdate(BaseModel):
    category_name: str | None = None
    description: str | None = None
    image_url: str | None = None