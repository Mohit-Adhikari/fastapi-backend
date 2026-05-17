from typing import Optional

from pydantic import BaseModel, Field
from datetime import datetime


class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: str
    password: str
    company: str= None
    age: int

class UserLogin(BaseModel):
    
    email:str
    password:str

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
    #id: int
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    company: Optional[str] = None
    age: Optional[int] = None

class CommentCreate(BaseModel):
    comment: str
    time: datetime =Field(default_factory=datetime.utcnow)
    agree: int=Field(default=0)
    #user_id:int
    company_id: int
    label:str=None

class AdminCreate(BaseModel):
    credential:str
    password:str

class AdminLogin(BaseModel):
    credential:str
    password:str

class CommentUpdate(BaseModel):
    text: str

class CommentView(BaseModel):
    comment: str
    time:datetime
    type:str
    company_id:int

class CommentAgree(BaseModel):
    comment_id: int
    agree: int

class CommentDisagree(BaseModel):
    comment_id:int
    disagree: int

class ClassificatioData(BaseModel):
    text: str

