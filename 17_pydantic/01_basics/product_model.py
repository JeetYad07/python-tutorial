from pydantic import BaseModel

class Product(BaseModel):
    id:int
    name:str
    price:float
    in_stock:bool = True

product_one = Product(id=1, name="Laptop",price=123.2)
product_two= Product(id=2, name="Mouse",price=33.2)
product_three= Product(id=3, )