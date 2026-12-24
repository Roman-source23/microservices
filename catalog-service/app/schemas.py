from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import mapped_column


class Product(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str
    description: str
    price: int
    image: str

class ProductSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str = Field(default_factory=lambda:str(uuid4()))
    name: str
    description: str
    price: int
    image: str
    category: str

class ProductCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str
    description: str
    price: int
    image: str
    category: str

class ProductRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    product_id: str
    name: str
    description: str
    price: int
    image: str
    category: str

