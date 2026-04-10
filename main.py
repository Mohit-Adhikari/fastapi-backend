from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    first_name: str
    last_name: str
    email: str
    password: str
    company: str= None
    age: int

class Company(BaseModel):
    name: str
    rating:float
    address: str
    email: str
    phone: int
    established_year: int

class CompanyUpdate(BaseModel):
    name: Optional[str] = None
    rating: Optional[float] = None
    address: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[int] = None
    established_year: Optional[int] = None
    
class UpdateUser(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    company: Optional[str] = None
    age: Optional[int] = None


users=[]
companys = []
@app.get("/")
def root():
    return users

@app.get("/getusers")
def get_users(first_name: str):
    for user in users:
        if user.first_name == first_name:
            return user 

    
@app.patch("/users/{first_name}")
def update_user(first_name: str, updates: UpdateUser):
    for user in users:
        if user.first_name == first_name:
            update_data = updates.dict(exclude_unset=True)

            for key, value in update_data.items():
                setattr(user, key, value)

            return user

    raise HTTPException(status_code=404, detail="User not found")

@app.delete("/users/{first_name}")
def delete_user(first_name: str):
    for user in users:
        if user.first_name == first_name:
            users.remove(user)
            return {"message": "User deleted successfully"}
    raise HTTPException(status_code=404, detail="User not found")

@app.post("/users")
def create_user(user: User):
    users.append(user)
    return user

@app.post("/companys")
def create_company(company: Company):
    companys.append(company)
    return company

@app.get("/getcompanys")
def get_companys(name: str):
    for company in companys:
        if company.name == name:
            return company

@app.patch("/companys/{name}")
def update_company(name: str, updates: CompanyUpdate):
    for company in companys:
        if company.name == name:
            update_data = updates.dict(exclude_unset=True)

            for key, value in update_data.items():
                setattr(company, key, value)

            return company

    raise HTTPException(status_code=404, detail="Company not found")

@app.delete("/companys/{name}")
def delete_company(name: str):
    for company in companys:
        if company.name == name:
            companys.remove(company)
            return {"message": "Company deleted successfully"}
    raise HTTPException(status_code=404, detail="Company not found")



