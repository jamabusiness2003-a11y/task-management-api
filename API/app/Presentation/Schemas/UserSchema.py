from pydantic import Field
from pydantic import BaseModel

class UserCreate(BaseModel):
    username : str = Field(min_length=10, max_length=100)
    email : str = Field(min_length=10, max_length=100)
    password : str = Field(min_length=10, max_length=100)
    firstName : str = Field(min_length=1, max_length=100)
    lastName : str = Field(min_length=1, max_length=100)