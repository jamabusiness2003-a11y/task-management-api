from app.Presentation.Schemas.UserBase import UserBase
from app.DataAccess.Models.User import Role
from typing import Optional

class UserCreate(UserBase):
    pass

class UserUpdate(UserBase):
    username: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    firstName: Optional[str] = None
    lastName: Optional[str] = None
    role: Optional[Role] = None