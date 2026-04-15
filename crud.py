from sqlalchemy.orm import Session
from schemas import UserCreate, UpdateUser
from model import User

def create_user(db: Session, user: UserCreate):
    db_user = User(first_name=user.first_name, last_name=user.last_name, email=user.email, company=user.company, age=user.age)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_users(db: Session, first_name:str):
    user=db.query(User).filter(User.first_name==first_name).first()
    return user

def update_user(db: Session, data:UpdateUser):
    _user=db.query(User).filter(User.first_name==data.first_name).first()
    update_data = data.dict(exclude_unset=True)
    for key,value in update_data.items():
        setattr(_user,key,value)
    db.add(_user)
    db.commit()
    db.refresh(_user)
    return _user

def delete_user(db: Session, first_name: str):
    _user=db.query(User).filter(User.first_name==first_name).first()
    db.delete(_user)
    db.commit()
    return "USer has been deleted"

    
