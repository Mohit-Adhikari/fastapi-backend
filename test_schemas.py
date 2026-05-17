import pytest
from schemas import (
    UserCreate, UserLogin, CompanyCreate, CompanyUpdate, 
    UpdateUser, CommentCreate, CommentUpdate, CommentView,
    CommentAgree
)
from datetime import datetime
from pydantic import ValidationError

class TestUserSchema:
    def test_user_create_valid(self):
        user=UserCreate(
            first_name="Mohit",
            last_name="Adhikari",
            email="adhikari.mhtp@gmail.com",
            password="hansome",
            company="Verisk",
            age=20,
        )
        assert user.first_name== "Mohit"
        assert user.email=="adhikari.mhtp@gmail.com"

    def test_user_creare_invalid(self):
        with pytest.raises(ValidationError):
            user=UserCreate(
                first_name="Mohit",
                email="adhikari.mhtp@gmail.com",
                password="hansome",
                company="Verisk",
                age=20
        )