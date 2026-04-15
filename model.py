from sqlalchemy import Column, Integer, String, Float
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