from typing import Optional

from pydantic import BaseModel

class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: str
    #password: str
    company: str= None
    age: int

class CompanyCreate(BaseModel):
    name: str
    rating:float
    address: str
    email: str
    phone: int
    established_year: int
    description: str
    field:str

class CompanyUpdate(BaseModel):
    name: Optional[str] = None
    rating: Optional[float] = None
    address: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[int] = None
    established_year: Optional[int] = None
    description:Optional[str]=None
    field:Optional[str]=None

class UpdateUser(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    company: Optional[str] = None
    age: Optional[int] = None



    class Config:
        from_attributes = True