from pydantic import BaseModel, field_validator
from typing import Optional

class BookValidator(BaseModel):
    title:str
    author:str
    price:float
    category:str

    @field_validator("price")
    def price_must_be_positive(cls,value):
        if value <=0:
            raise ValueError("Price must be a positive")
        return value

    @field_validator("title")
    def title_not_empty(cls, value):
        if not value.strip():
            raise ValueError("Title cannot be empty")
        return value


class MemberValidator(BaseModel):
    name:str
    email:str
    age:int

    @field_validator("age")
    def age_must_be_positive(cls, value):
        if value <5 or value >120:
            raise ValueError("Age must be between 5 and 120")
        return value
    
    @field_validator("email")
    def email_must_be_valid(cls, value):
        if "@" not in value:
            raise ValueError("Email musy be valid")
            return value
