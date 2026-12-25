from typing import Optional, List, Union
from pydantic import BaseModel

class Address(BaseModel):
    street: str
    city: str
    postal_code:str
    country:str

class Company(BaseModel):
    name: str
    address: Optional[Address] = None

class Employee(BaseModel):
    name:str
    company:Optional[Company] = None

class TextContent(BaseModel):
    type: str = "text"
    content: str

class ImageContent(BaseModel):
    type: str = "image"
    url:str
    alt_text: str

class Article(BaseModel):
    title: str
    sections: List[Union[TextContent, ImageContent]]

class Country(BaseModel):
    name: str
    code: str

class State(BaseModel):
    name:str
    country: Country

class City(BaseModel):
    name:str
    state: State

class DetailedAddress(BaseModel):   # renamed: a second "Address" would replace the first one
    street: str
    city: City
    postal_code: str

class Organisation(BaseModel):
    name:str
    head_quarter: DetailedAddress
    branches: List[DetailedAddress] = []
