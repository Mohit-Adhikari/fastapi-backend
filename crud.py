from sqlalchemy.orm import Session
from schemas import UserCreate
from model import User

def create_user(db: Session, user: UserCreate):
    db_user = User(first_name=user.first_name, last_name=user.last_name, email=user.email, company=user.company, age=user.age)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user