from pydantic import BaseModel, Field
from app.DataAccess.Models.User import Role
from datetime import datetime

class UserBase(BaseModel):
    # model_config = ConfigDict(from_attributes=True)
    
    id : int
    username : str = Field(min_length=10, max_length=100)
    email : str = Field(min_length=10, max_length=100)
    firstName : str = Field(min_length=1, max_length=100)
    lastName : str = Field(min_length=1, max_length=100)
    role : Role
    createdAt : datetime | None = None
    updatedAt: datetime | None = None
