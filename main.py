from typing import Optional

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
import pickle
from services.services import PermissionChecker

with open('model.pkl', 'rb') as f:
    pkl_model = pickle.load(f)
with open('vectorizer.pkl', 'rb') as f:
    cv = pickle.load(f)

import crud
import schemas
import database
import model
from services.services import get_current_user, get_password_hash

app = FastAPI()
database.Base.metadata.create_all(bind=database.engine)

users=[]
companys = []
@app.get("/")
def root():
    return 'Welcome to the User and Company Management API!'

@app.post("/register")
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    hashed_password = get_password_hash(user.password)
    return crud.create_user(db, schemas.UserCreate(
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
        password=hashed_password,
        company=user.company,
        age=user.age
    ))
@app.post("/admin/register")
def create_admin(admin: schemas.AdminCreate, db: Session = Depends(database.get_db)):
    hashed_password = get_password_hash(admin.password)
    return crud.create_admin(db, schemas.AdminCreate(
        credential=admin.credential,
        password=hashed_password        
    ))

@app.post("/admin/login")
def read_admin(admin: schemas.AdminLogin, db: Session = Depends(database.get_db)):
    return crud.authenticate_admin(db, admin.credential, admin.password)


@app.post("/company")
def create_company(company:schemas.CompanyCreate, db: Session= Depends(database.get_db), admin=Depends(PermissionChecker('admin'))):
    return crud.create_company(db, company)

@app.post("/login")
def read_user(user: schemas.UserLogin, db: Session = Depends(database.get_db)):
    return crud.authenticate_user(db, user.email, user.password )

@app.get("/company")
def read_company(name:str, db: Session= Depends(database.get_db)):
    return crud.get_company(db, name)

@app.patch("/company")
def update_company(company:schemas.CompanyUpdate, db: Session=Depends(database.get_db), admin=Depends(PermissionChecker('admin'))):
    return crud.update_company(db, company)

@app.patch("/users")
def update_user(user: schemas.UpdateUser, db: Session= Depends(database.get_db), current_user: model.User = Depends(get_current_user)
 ):
    return crud.update_user(db, user, current_user)

@app.patch("/admin/{user_id}")
def update_user_admin(user: schemas.UpdateUser, user_id:int,db:Session=Depends(database.get_db),admin=Depends(PermissionChecker('admin'))):
    return crud.update_user_admin(db,user,user_id)
                      

@app.delete("/admin/{user_id}")
def delete_user_admin(user_id:int, db: Session= Depends(database.get_db), admin=Depends(PermissionChecker('admin'))):
    return crud.delete_user(db, user_id)

@app.delete("/user/")
def delete_user(db:Session=Depends(database.get_db), current_user: model.User = Depends(get_current_user)):
    return crud.delete_user(db, current_user.id)

@app.delete("/company")
def delete_company(name:str, db: Session= Depends(database.get_db), admin=Depends(PermissionChecker('admin'))):
    return crud.delete_company(db, name)

@app.post("/comment")
def create_comment(comment: schemas.CommentCreate, db: Session= Depends(database.get_db), current_user: model.User=Depends(get_current_user)):
    transformed_text = cv.transform([comment.comment])
    prediction = pkl_model.predict(transformed_text)
    probability=pkl_model.predict_proba(transformed_text)
    print(probability[0])
    comment.label=prediction[0]
    return crud.create_comment(db, comment, current_user)

@app.post("/comment/{c_id}/agree")
def agree_comment(c_id:int, db:Session= Depends(database.get_db), current_user:model.User=Depends(get_current_user)):
    return crud.agree(db,c_id,current_user.id)

@app.put("/comment/{c_id}")
def update_comment(c_id:int, data: schemas.CommentUpdate, db:Session=Depends(database.get_db), current_user:model.User=Depends(get_current_user)):
    return crud.update_comment(db,c_id,current_user.id,data.text)

@app.delete("/comment/{c_id}")
def delete_comment(c_id:int, db: Session= Depends(database.get_db),current_user:model.User=Depends(get_current_user)):
    return crud.comment_delete(db,c_id,current_user.id)

@app.delete("/admin/comment/{c_id}")
def delete_comment_admin(c_id:int, db: Session= Depends(database.get_db),admin=Depends(PermissionChecker('admin'))):
    return crud.comment_delete_admin(db,c_id)

@app.get("/admin/user")
def  get_all_users_admin(skip:int=20, limit:int=10, db: Session= Depends(database.get_db),admin=Depends(PermissionChecker('admin'))):
    return crud.get_all_users(db,skip, limit)

@app.get("/companys")
def get_all_companys(skip:int=20, limit:int=10,db: Session= Depends(database.get_db)):
    return crud.get_all_company(db, skip, limit)

@app.get("/comment/{company_id}")
def get_all_comments_of_company( company_id:int,skip:int=20, limit:int=10,db: Session= Depends(database.get_db),):
    return crud.get_all_comment_company(skip, limit, company_id, db)

@app.get("/company")
def get_specific_company(name:str, db:Session=Depends(database.get_db)):
    return crud.get_company(name,db)

@app.get("/users")
def get_specific_user(name:str, db:Session=Depends(database.get_db)):
    return crud.get_users(db,name)


  



