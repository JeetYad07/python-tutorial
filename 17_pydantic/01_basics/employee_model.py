from typing import Optional
from pydantic import BaseModel, Field

class Employee(BaseModel):
    id: int
    name: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Employee Name",
        examples=["Jeet Yadav"]
    )
    department: Optional[str] = "General"
    salary: float = Field(
        ...,
        ge=10000,
        le=150000,
        description="Employee Salary",
        examples=[20000]
    )
    email: str = Field(..., pattern=r"^[\w.+-]+@[\w-]+\.[\w.]+$", description="Employee Email")
    phone: str = Field(..., pattern=r"^\+?\d{10,13}$", description="10 to 13 digits, optional leading +")
    age:int = Field(
        ...,
        ge=0,
        le=150,
        description="Employee Age"
    )
    discount:float = Field(
        ...,
        ge=0,
        le=100,
        description="Discount percentage"
    )