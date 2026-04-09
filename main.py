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
    address: str
    email: str
    phone: int
    established_year: int
    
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



