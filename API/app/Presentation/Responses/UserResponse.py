from pydantic import BaseModel
from app.DataAccess.Models.User import Role
from typing import Optional
from datetime import datetime

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    firstName: str
    lastName: str
    role: Role
    createdAt: Optional[datetime] = None
    updatedAt: Optional[datetime]  = None
