# print(f"Let's start pydantic journey")
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    is_active: bool

input_data = {"id":1,"name":"Jeet","is_active":True}

user1 = User(**input_data)
print(user1)