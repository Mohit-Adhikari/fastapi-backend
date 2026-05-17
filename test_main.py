from sqlalchemy.exc import IntegrityError
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from main import app  # your file name
from database import Base, get_db

# 🔥 Use PostgreSQL test DB
TEST_DATABASE_URL = "postgresql://postgres:123456@localhost:5432/test"

engine = create_engine(TEST_DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables in test DB
Base.metadata.create_all(bind=engine)

# Dependency override
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def clean_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

@pytest.fixture
def create_user():
    response=client.post("/register", json={        
        "first_name": "Mohit",
        "last_name": "Adhikari",
        "email": "mohit@test.com",
        "password": "123456",
        "company": "ABC",
        "age": 22    
    })
    assert response.status_code==200
    yield response.json()
 
@pytest.fixture
def create_company():
    response=client.post("/company", json={
        'name': 'Verisk',
        'rating':4.9,
        'address':'Pulchowk, Lalitpur',
        'email':'verisk',
        'phone':'9863',
        'established_year':2012,
        'description':'We want you mohit, come join us and grow',
        'field':'computer engineering'
    })
    assert response.status_code==200
    data=response.json()
    yield data
    

@pytest.fixture
def user(create_user):  
    
    response=client.post("/login", json={
        'email':'mohit@test.com',
        'password':'123456'})    
    yield response.json(), create_user
    assert response.status_code==200

@pytest.fixture
def comment(user, create_company):
     token,data=user
     response=client.post("/comment",json={
         'company_id':create_company.get('id'),
         'comment': 'I want to work here',
         'user_id': data.get('id')
     },headers={
         'Authorization':f'Bearer {token}'
     })
     yield user, create_company, response.json()
     assert response.status_code==200
    
def test_user_registration_response_structure():
    """Validate response body structure for user registration"""
    response = client.post("/register", json={
        "first_name": "Mohit",
        "last_name": "Adhikari",
        "email": "mohit@test.com",
        "password": "123456",
        "company": "ABC",
        "age": 22
    })   
    
    assert response.status_code == 200
    data = response.json()

    assert 'id' in data
    assert 'first_name' in data
    assert 'email' in data

    assert isinstance(data['age'], int)
    assert isinstance(data['email'], int) is False

def test_duplicate_email(create_user):
    response=client.post("/register", json={        
        "first_name": "Mohit",
        "last_name": "Adhikari",
        "email": "mohit@test.com",
        "password": "123456",
        "company": "ABC",
        "age": 22    
    })
    assert response.status_code==400
    data=response.json()
    assert 'detail' in data
    assert 'already registered' in data['detail']

def test_invalid_email(create_user):
    response=client.post("/login", json={
        'email':'mohit@test.com',
        'password':'1234567'})
    data=response.json()
    assert response.status_code==400
    assert 'detail' in data
    assert 'wrong' in data['detail']

def test_company_creation_response_values():
    """Validate response body contains correct values"""
    company_data = {
        "name": "Verisk",
        "rating": 4.9,
        "address": "Pulchowk, Lalitpur",
        "email": "verisk@company.com",
        "phone": 9863,
        "established_year": 2012,
        "description": "We want you, come join us",
        "field": "computer engineering"
    }
    response = client.post("/company", json=company_data)
    data = response.json()

    assert data['name']=="Verisk"
    assert data['rating']==4.9
    assert data['phone']==9863  
      



def test_comment(user, create_company):
     token,data=user
     response=client.post("/comment",json={
         'company_id':create_company.get('id'),
         'comment': 'I want to work here',
         'user_id': data.get('id')
     },headers={
         'Authorization':f'Bearer {token}'
     })
     assert response.status_code==200

def test_invalid_comment_with_wrong_auth(user, create_company):
     token,data=user
     mama='hansome'
     response=client.post("/comment",json={
         'company_id':create_company.get('id'),
         'comment': 'I want to work here',
         'user_id': data.get('id')
     },headers={
         'Authorization':f'Bearer {mama}'
     })
     assert response.status_code==403
     data= response.json()
     assert 'detail' in data
     assert 'Could not validate token' in data['detail']

def test_invalid_comment_with_wrong_companyid(user, create_company):
     with pytest.raises(IntegrityError):
        token,data=user
        mama='hansome'
        response=client.post("/comment",json={
            'company_id':7,
            'comment': 'I want to work here',
            'user_id': data.get('id')
        },headers={
            'Authorization':f'Bearer {token}'
        })
     
    #  assert response.status_code==404
    #  data= response.json()
    #  assert 'detail' in data
    #  assert 'Could not validate token' in data['detail']
    

def test_comment_agree(comment):
    user_,create_company_,comment_=comment
    token,data=user_
    response=client.post(f"/comment/{comment_['id']}/agree", headers={
         'Authorization':f'Bearer {token}'

    })
    assert response.status_code==200

def test_comment_agree(comment):
    user_,create_company_,comment_=comment
    token,data=user_
    response=client.post(f"/comment/{comment_['id']}/agree", headers={

    })
    assert response.status_code==401


def test_update_comment(comment):
    tx="I wish i could work here"
    user_data,create_company_data,comment_data=comment
    token, data=user_data
    response=client.put(f"/comment/{comment_data['id']}",json={},headers={
         'Authorization':f'Bearer {token}'
    })
    assert response.status_code==422

def test_delete_comment(comment):
    user_data,create_company_data,comment_data=comment
    token, data=user_data
    response=client.delete(f"/comment/{comment_data['id']}",headers={
         'Authorization':f'Bearer {token}'
    })
    assert response.status_code==200

def test_delete_comment_by_another_user(comment):
    user_data,create_company_data,comment_data=comment

    register_response=client.post("/register", json={        
        "first_name": "Mishan",
        "last_name": "Adhikari",
        "email": "mishan@test.com",
        "password": "123456",
        "company": "ABC",
        "age": 22    
    })
    login_response=client.post("/login", json={
        'email':'mishan@test.com',
        'password':'123456'}) 
    token=login_response.json()
    comment_response=client.delete(f"/comment/{comment_data['id']}",headers={
         'Authorization':f'Bearer {token}'
    })
    assert comment_response.status_code==403

def test_verify_db_effect_delete(comment):
    user_data,create_company_data,comment_data=comment
    token, data=user_data
    response=client.delete(f"/comment/{comment_data['id']}",headers={
         'Authorization':f'Bearer {token}'
    })
    response_2=client.delete(f"/comment/{comment_data['id']}",headers={
         'Authorization':f'Bearer {token}'
    })
    assert response_2.status_code in [403,405]

    
    













# def test_login(create_user):
#     response=client.post("/login", json={
#         'email':'mishan@test.com',
#         'password':'123456'})
#     print(response.json()) 
       
#     assert response.status_code==200

# def test_update_user(user, create_company):
#     token, user_id= user
#     response= client.patch("/users", json={"company":"verisk"} , headers={
#         "Authorization": f"Bearer {token}"
#     }    
#     )
#     assert response.status_code==200

# def test_comment(user, create_company):
#     token, user_id= user
#     response=client.post("/comment",json={
#         'company_id':create_company,
#         'comment': 'I want to work here',
#         'user_id': user_id
#     },
#     headers={'Authorization':f'Bearer {token}'}
#     )
#     assert response.status_code==200

