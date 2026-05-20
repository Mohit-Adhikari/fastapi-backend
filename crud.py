from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import update
from schemas import *
from model import *
from services.services import verify_password, create_access_token
from sqlalchemy import func

def create_user(db: Session, user: UserCreate):
    db_user=db.query(User).filter(User.email==user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    dbb_user = User(first_name=user.first_name, 
                   last_name=user.last_name, 
                   email=user.email, 
                   password=user.password,
                   company=user.company, 
                   age=user.age)
    db.add(dbb_user)
    db.commit()
    db.refresh(dbb_user)   
    return dbb_user 

def create_admin(db: Session, admin: AdminCreate):
    db_admin=db.query(Admin).filter(Admin.credential==admin.credential).first()
    if db_admin:
        raise HTTPException(status_code=400, detail="Admin already registered")
    db_admin=Admin(
        credential=admin.credential,
        password=admin.password,
    )
    db.add(db_admin)
    db.commit()
    db.refresh(db_admin)
    return db_admin

def authenticate_admin(db:Session, credential: str, password:str):
     db_admin=db.query(Admin).filter(Admin.credential==credential).first()
     if db_admin and verify_password(password, db_admin.password):
          jwt=create_access_token({
               "admin_id":db_admin.id,
               "role":'admin'
          })
          return jwt
     else:
        raise HTTPException(status_code=400, detail="either email or password is wrong")


def authenticate_user(db:Session, email: str, password:str):
     db_user=db.query(User).filter(User.email==email).first()
     if db_user and verify_password(password, db_user.password):
          jwt=create_access_token({
               "email": db_user.email,
               "user_id":db_user.id,
               "role":'user'
          })
          return jwt
     else:
        raise HTTPException(status_code=400, detail="either email or password is wrong")       
  

def create_company(db: Session, company: CompanyCreate):
    db_company= Company(name=company.name,
                        rating= company.rating,
                        address=company.address,
                        email=company.email,                      
                        phone= company.phone,
                        established_year= company.established_year,
                        description= company.description,
                        field=company.field)
    db.add(db_company)
    db.commit()
    db.refresh(db_company)
    return db_company

def get_users(db: Session, first_name:str):
    user=db.query(User).filter(func.lower(User.first_name)==first_name.lower()).all()
    return user

def get_company(db: Session, name:str):
    company=db.query(Company).filter(func.lower(Company.name)==name.lower()).first()
    comment=db.query(Comment).filter(Comment.company_id==company.id).all()
    return {
            "name": company.name,
            "address": company.address,
            "phone": company.phone,
            "description": company.description,
            "rating": company.rating,
            "id": company.id,
            "email": company.email,
            "established_year": company.established_year,
            "field": company.field,
            "comments":comment
}

def get_all_comment_company( skip:int, limit:int, id: int,db: Session):
        comment=db.query(Comment).filter(Comment.company_id==id).offset(skip).limit(limit).all()
        return comment


def update_user_admin(db: Session, data:UpdateUser, user_id:int):
    _user=db.query(User).filter(User.id==user_id).first()
    if _user:
        update_data = data.dict(exclude_unset=True)
        for key,value in update_data.items():
            setattr(_user,key,value)
        db.add(_user)
        db.commit()
        db.refresh(_user)
        return _user
    else:
         raise HTTPException(status_code=403,detail="can not change other users details" )

def update_user(db: Session, data:UpdateUser, current_user:User):
    _user=db.query(User).filter(User.id==current_user.id).first()
    if _user:
        update_data = data.dict(exclude_unset=True)
        for key,value in update_data.items():
            setattr(_user,key,value)
        db.add(_user)
        db.commit()
        db.refresh(_user)
        return _user
    else:
         raise HTTPException(status_code=403,detail="can not change other users details" )

def update_company(db:Session, data: CompanyUpdate):
    company=db.query(Company).filter(Company.name==data.name).first()
    update_data= data.dict(exclude_unset=True)
    for key,value in update_data.items():
        setattr(company,key, value)
    db.commit()
    db.refresh(company)
    return company

def delete_user(db: Session, user_id: int):
    _user=db.query(User).filter(User.id==user_id).first()
    db.delete(_user)
    db.commit()
    return "USer has been deleted"

def delete_company(db: Session, name: str):
    company=db.query(Company).filter(Company.name==name).first()
    db.delete(company)
    db.commit()
    return "Company has been deleted"    

def create_comment(db: Session, comment=CommentCreate, user=User):
    com=Comment(
        comment=comment.comment,
        time=comment.time,
        company_id= comment.company_id,     
        user_id=user.id, 
        label=comment.label          
            )
    db.add(com)
    db.commit()
    db.refresh(com)
    return com

def update_comment(db:Session, c_id:int, u_id:int, text:str):
        com=db.query(Comment).filter(Comment.id==c_id).first()
        if not com:
            raise HTTPException(status_code=404, detail="Comment not found")
        if com.user_id==u_id:
            db.execute(update(Comment).where(Comment.id==c_id , Comment.user_id==u_id).values(comment=text))
            db.commit()
            return {" Comment updated sucessfully "}
        else:
             raise HTTPException(status_code=403, detail="Unauthorized edit")    


def agree(db: Session, c_id=int, u_id=int):
    existing= db.query(Comments_Agree).filter_by(user_id=u_id,comment_id=c_id).first()
    if existing:
            db.delete(existing)
            db.execute(update(Comment).where(Comment.id==c_id).values(agree=Comment.agree-1))


    else:
            db.execute(update(Comment).where(Comment.id==c_id).values(agree=Comment.agree+1))
            agr=Comments_Agree(comment_id=c_id,user_id=u_id)
            db.add(agr)

    db.commit()
    return "Comment agreed"

def comment_delete(db: Session, c_id=int, u_id=int):
     data= db.query(Comment).filter(Comment.id==c_id, Comment.user_id==u_id).first()
     if not data:
          raise HTTPException(status_code=403, detail="Not authorized to delete")
     else:
        db.delete(data)
        db.commit()
     if data == 0:
        return {"error": "Comment not found"}
     else:
        return {"message": "Comment deleted successfully"}

def comment_delete_admin(db: Session, c_id=int):
     data= db.query(Comment).filter(Comment.id==c_id).first()
     if not data:
          raise HTTPException(status_code=403, detail="No comment found")
     else:
        db.delete(data)
        db.commit()
     if data == 0:
        return {"error": "Comment not found"}
     else:
        return {"message": "Comment deleted successfully"}

def get_all_users(db: Session, skip: int, limit: int):
    users=db.query(User).offset(skip).limit(limit).all()
    return users

def get_all_company(db:Session, skip:int, limit:int):
    company=db.query(Company).offset(skip).limit(limit).all()
    return company

    









    
