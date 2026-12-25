from typing import List, Optional
from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str
    postal_code:str
    country:str

class User(BaseModel):
    id: int
    name: str
    address: Address # model composition

address = Address(
    street = "13 Cross Neeladri nagar",
    city="Bengaluru",
    postal_code = "560100",
    country="India",
)

user = User(
    id=1,
    name="Jeet Yadav",
    address=address,
)

user_data = {
    "id":1,
    "name":"Heer",
    "address":{
        "street":"13 cross something",
        "city":"Bengaluru",
        "postal_code":"560100",
        "country":"India"
    }
}

user = User(**user_data)
print(user)