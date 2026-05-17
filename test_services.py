import pytest
from datetime import datetime, timedelta
from unittest.mock import patch, MagicMock
from services.services import (
    get_password_hash, verify_password, 
    create_access_token, get_current_user
)
from fastapi import HTTPException
import jwt
import os

@pytest.fixture
def password():
    return "password"

@pytest.fixture
def hashed_password(password):
    return get_password_hash(password)

# @pytest.fixture
# def test_v_env():
#     with patch.dict(os.environ,{
#         'SECRET_KEY': 'test-secret-key',
#         'ALGORITHM': 'HS256'
#     }):
#         yield

@pytest.fixture
def test_v_env():
    with patch("services.services.SECRET_KEY", "test-secret-key"), \
         patch("services.services.ALGORITHM", "HS256"):
        yield

@pytest.fixture
def data():
    return {"user_id": 1, "email": "test@example.com"}

class TestPassowrdHasshing:
    def test_get_password_hash(self, password,hashed_password):
        assert password !=hashed_password
        assert len(hashed_password)>20
    
    def test_verify_password(self, password, hashed_password):
        assert verify_password(password,hashed_password) is True

class TestTokenVerification:
    def test_create_acess_token(self,data, test_v_env):
        token=create_access_token(data)
        assert isinstance(token, str)
        assert len(token)>20
    def test_create_acess_token_expire(self, data, test_v_env):
        expire_delta=timedelta(minutes=30)
        token=create_access_token(data,expire_delta)
        assert isinstance(token, str)
        assert len(token)>20
    def test_create_access_token_payload(self, data, test_v_env):
        token = create_access_token(data)
        payload = jwt.decode(token, "test-secret-key", algorithms=["HS256"])
        assert payload["user_id"] == 1
        assert payload["email"] == "test@example.com"





    
      
        