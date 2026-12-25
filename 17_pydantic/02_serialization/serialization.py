from pydantic import BaseModel, field_serializer
from typing import List
from datetime import datetime

class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    id:int
    name:str
    email:str
    is_active:bool = True
    createdAt: datetime
    address:Address
    tags:List[str] = []

    @field_serializer("createdAt")
    def format_created_at(self, v: datetime) -> str:
        return v.strftime('%d-%m-%Y %H:%M:%S')

user = User(
    id=1,
    name="Jeet",
    email="jeet@jeet.com",
    createdAt=datetime(2026,12,25,16,50,15),
    address=Address(
        street="Something",
        city="Bengaluru",
        zip_code="009900"
    ),
    is_active=False,
    tags=["premium","subscriber"],
)

python_dict=user.model_dump() # convert into dic
print(user)
print("="*30)
print(python_dict)

json_str = user.model_dump_json()
print("="*30)
print(json_str)