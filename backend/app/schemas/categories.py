from pydantic import BaseModel, Field


class CategoryCreate(BaseModel):
    category_name: str = Field(
        min_length=2,
        max_length=100
    )
    description: str | None = Field(
        default=None,
        max_length=500
    )


class CategoryUpdate(BaseModel):
    category_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )
    description: str | None = Field(
        default=None,
        max_length=500
    )


class CategoryResponse(BaseModel):
    category_code: str
    category_name: str
    description: str | None = None
    image_url: str | None = None

    model_config = {
        "from_attributes": True
    }