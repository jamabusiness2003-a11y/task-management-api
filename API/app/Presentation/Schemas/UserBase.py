from pydantic import BaseModel, Field

class UserBase(BaseModel):
    # model_config = ConfigDict(from_attributes=True)  
    username : str = Field(min_length=10, max_length=100)
    email : str = Field(min_length=10, max_length=100)
    password : str 
    firstName : str = Field(min_length=1, max_length=100)
    lastName : str = Field(min_length=1, max_length=100)