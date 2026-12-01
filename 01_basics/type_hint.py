# from dataclasses import dataclass

# @dataclass
# class User:
#     id:int
#     name:str

# USERS = {1 : User(id = 1, name="Jeet")}
# POSTS = {1: ["Hello World","Learning Fastapi"]}
# # print(USERS.get(1))
# # print(USER.id)
# def find_user(user_id:int) -> User | None:
#     return USERS.get(user_id)

# def find_post(user_id:int) -> list[str]:
#     return POSTS.get(user_id)

# def get_user(user_id:int, include_post: bool = False) -> dict | None:
#     user = find_user(user_id)
#     if user is None:
#         return "User Not Found"

#     result = {"id":user.id, "name":user.name}
#     if (include_post):
#         result["posts"] = find_post(user_id)
#     return result

# print(get_user(1))
# print(get_user(1, 0))
# # print(find_user(1))

# Memory hook: "Python ignores hints; Pydantic obeys them."

## same thing we can achieve using pydantic
from pydantic import BaseModel 

class UserIn(BaseModel):
    name: str
    age: int

print(UserIn(name="Jeet",age="23")) # works: age is converted to the int 25
print(UserIn(name="Jeet",age="abs")) # raises ValidationError