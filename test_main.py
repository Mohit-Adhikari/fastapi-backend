from fastapi.testclient import TestClient
from main import app
import database

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome" in response.json()

"""def test_create_user():
    payload={
        "first_name": "Isha",
        "last_name": "Bista",
        "email": "ishamisha@gmail.com",    
        "company": "luckyitsolution",
        "age": 20
    }
    response = client.post("/users/", json=payload)
    assert response.status_code==200"""

"""def test_create_company():
    payload={
        "name": "Infinite Solution",
        "rating": 4.5,
        "address": "Harisar",
        "email": "Infinite Nepal",
        "phone": 98653,
        "established_year": 1996,
        "description": "It has long process of the process",
        "field": "IT"
    }
    respone=client.post("/company", json=payload)
    assert respone.status_code==200"""
def test_get_user():
    response = client.get("/users?first_name=Isha")
    assert response.status_code == 200

def test_get_company():
    response = client.get("/users?first_name=Infinite Solution")
    assert response.status_code == 200

def test_update_company():
    payload={
        "name": "Infinite Solution",
        "rating": 4.8,
        "address": "Harisar",
        "email": "Infinite Nepal",
        "phone": 98653,
        "established_year": 1996,
        "description": "It has long process of the process",
        "field": "IT"
    }
    response = client.patch("/company", json=payload)
    assert response.status_code == 200

def test_update_user():
    payload={
        "first_name": "Isha",
        "last_name": "Adhikari",            
        "company": "mohit home",
        "age": 21
    }
    response = client.patch("/user", json=payload)
    assert response.status_code == 200

def test_delete_user():
    response= client.delete("/user/string")
    assert response.status_code == 200

def test_delete_user():
    response = client.delete("/company?name=Infinite Solution")
    assert response.status_code == 200

    
    

