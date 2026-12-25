from pydantic import BaseModel
from typing import List, Optional, Dict

class Cart(BaseModel):
    user_id : int
    items: List[str]
    quantities:Dict[str,int]

class BlogPost(BaseModel):
    title: str
    content: str
    image_url: Optional[str] = None


# as a dictionary
cart_data = {
    "user_id": 123,
    "items":["Laptop","Mobile","Keyboard"],
    "quantities":{"laptop":2,"mobile":3,"keyboard":2},
}

cart = Cart(**cart_data)

print(cart)