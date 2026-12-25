from pydantic import BaseModel, field_validator, model_validator
from datetime import datetime
class Person(BaseModel):
    first_name: str
    last_name: str

    @field_validator("first_name","last_name")
    @classmethod
    def names_must_be_capitalized(cls, v):
        if not v.istitle():
            raise ValueError("Names must be capitalized")
        return v

# data transformation pattern

class User(BaseModel):
    email: str

    @field_validator("email")
    @classmethod
    def normalize_email(cls, v):
        return v.lower().strip()

class Product(BaseModel):
    price: float # "$4.444" arrives as a str, the validator turns it into 4.444

    @field_validator("price", mode="before")
    @classmethod
    def parse_price(cls, v):
        if isinstance(v, str):
            return float(v.replace('$', ''))
        return v

class DateRange(BaseModel):
    start_date:datetime
    end_date:datetime

    @model_validator(mode="after")
    def validate_date_range(self):
        if self.start_date >= self.end_date:
            raise ValueError("end_date must be after start_date")
        return self
