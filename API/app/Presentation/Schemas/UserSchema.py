from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from app.DataAccess.Models.User import Role

class UserCreate(BaseModel):
    username : str = Field(max_length=100)
    email : str = Field(max_length=100)
    passwordHash : str = Field(max_length=100)
    firstName : str = Field(max_length=100)
    lastName : str = Field(max_length=100)

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : int
    username : str
    email : str
    firstName : str
    lastName : str
    role : Role
    createdAt : datetime
    updatedAt: datetime | None = None