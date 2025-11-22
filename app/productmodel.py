from pydantic import BaseModel
from typing import Optional


class ProductModel(BaseModel):
    id: int
    slug: str
    name: str
    price: int
    description: str
    quantity: int


class ProductUpdate(BaseModel):
    slug: Optional[str] = None
    name: Optional[str] = None
    price: Optional[int] = None
    description: Optional[str] = None
    quantity: Optional[int] = None

