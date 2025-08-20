from pydantic import BaseModel
from typing import Optional

# shared properties
class ItemBase(BaseModel):
    name: str
    price: float
    description: Optional[str] = None

# properties to receive on item creation
class ItemCreate(ItemBase):
    pass

# properties to return to client
class Item(ItemBase):
    id: int 

    class Config:
        from_attributes = True