from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, index=True)
    last_name = Column(String, index=True)    
    email = Column(String, unique=True, index=True)
    #password = Column(String)
    company = Column(String, index=True)
    age = Column(Integer)

class Company(Base):
    __tablename__="companys"

    id= Column(Integer,primary_key=True, index=True)
    name=Column(String, index=True)
    rating=Column(Float, index= True)
    address=Column(String, index= True)
    email=Column(String, unique=True, index=True)
    phone= Column(Integer, unique=True, index=True)
    established_year=Column(Integer, index=True)
    description=Column(String, unique=True)
    field= Column(String, index= True)

class Comment(Base):
    __tablename__="comment"

    id= Column(Integer, primary_key=True, index=True)
    comment= Column(String, index=True)
    time=Column(DateTime, index=True)
    agree=Column(Integer, index=True, default=0)
    #disagree= Column(Integer, index=True)
    company_id= Column(Integer, ForeignKey("companys.id"), index=True)
    user_id=Column(Integer,ForeignKey("users.id"), index=True)

class Comments_Agree(Base):
    __tablename__= "comments_agree"
    id= Column(Integer,primary_key=True, index=True)
    comment_id=Column(Integer,ForeignKey("comment.id"), index=True)
    user_id=Column(Integer, ForeignKey("users.id"), index=True)
    #agree= Column(Integer, index=True)

    __table_args__ = (
        UniqueConstraint("user_id", "comment_id", name="unique_user_post_like"),
    )    


class Comments_Disagree(Base):
    __tablename__= "comments_disagree"
    id= Column(Integer,primary_key=True, index=True)
    comment_id=Column(Integer,ForeignKey("comment.id"), index=True)
    disagree= Column(Integer, index=True)




