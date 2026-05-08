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

@app.post("/users", response_model=schemas.UserCreate)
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

@app.patch("/users")
def update_user(user: schemas.UpdateUser, db: Session= Depends(database.get_db)):
    return crud.update_user(db, user)

@app.delete("/user/{first_name}")
def delete_user(first_name:str, db: Session= Depends(database.get_db)):
    return crud.delete_user(db, first_name)

@app.delete("/company")
def delete_company(name:str, db: Session= Depends(database.get_db)):
    return crud.delete_company(db, name)

@app.post("/comment")
def create_comment(comment: schemas.CommentCreate, db: Session= Depends(database.get_db)):
    return crud.create_comment(db, comment)

@app.post("/{u_id}/comment/{c_id}/agree")
def agree_comment(u_id:int, c_id:int, db:Session= Depends(database.get_db)):
    return crud.agree(db,c_id,u_id,)

@app.put("/comment/{c_id}/{u_id}")
def update_comment(c_id:int, u_id:int, data: schemas.CommentUpdate, db:Session=Depends(database.get_db)):
    return crud.update_comment(db,c_id,u_id,data.text)

@app.delete("/comment/{c_id}/{u_id}")
def delete_comment(c_id:int, u_id:int, db: Session= Depends(database.get_db)):
    return crud.comment_delete(db,c_id,u_id)

  



