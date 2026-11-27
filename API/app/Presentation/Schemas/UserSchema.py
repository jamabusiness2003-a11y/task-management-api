from pydantic import Field
from app.Presentation.Schemas.UserBase import UserBase

class UserCreate(UserBase):
    username : str = Field(min_length=10, max_length=100)
    email : str = Field(min_length=10, max_length=100)
    passwordHash : str = Field(min_length=10, max_length=100)
    firstName : str = Field(min_length=1, max_length=100)
    lastName : str = Field(min_length=1, max_length=100)