from typing import Optional

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session


import crud
import schemas
import database
import model

app = FastAPI()
database.Base.metadata.create_all(bind=database.engine)

users=[]
companys = []
@app.get("/")
def root():
    return 'Welcome to the User and Company Management API!'
"""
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

    
"""
@app.post("/users/", response_model=schemas.UserCreate)
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    return crud.create_user(db, user)
@app.post("/company")
def create_compant(company:schemas.CompanyCreate, db: Session= Depends(database.get_db)):
    return crud.create_company(db, company)

@app.get("/users")
def read_user(first_name: str, db: Session = Depends(database.get_db)):
    return crud.get_users(db,  first_name)

@app.get("/company")
def read_company(name:str, db: Session= Depends(database.get_db)):
    return crud.get_company(db, name)

@app.patch("/company")
def update_company(company:schemas.CompanyUpdate, db: Session=Depends(database.get_db)):
    return crud.update_company(db, company)

@app.patch("/user")
def update_user(user: schemas.UpdateUser, db: Session= Depends(database.get_db)):
    return crud.update_user(db, user)

@app.delete("/user/{first_name}")
def delete_user(first_name:str, db: Session= Depends(database.get_db)):
    return crud.delete_user(db, first_name)

@app.delete("/company")
def delete_company(name:str, db: Session= Depends(database.get_db)):
    return crud.delete_company(db, name)


  



