from enum import Enum
from datetime import datetime, timezone
from typing import Optional
from dataclasses import dataclass

class Role(Enum):
    REGISTERED_USER = "registered_user"
    ADMINISTRATER = "administrater"
    SUPPORT_STAFF = "support_staff"

@dataclass
class User:
    id: int
    username: str
    email: str
    passwordHash: str
    firstName: str
    lastName: str
    role: Role
    createdAt: Optional[datetime] = None
    updatedAt: Optional[datetime] = None

    def __post_init__(self) -> None:
        if not isinstance(self.username, str) or not self.username.strip():
            raise ValueError("The username can't be empty.")
        if not isinstance(self.email, str) or not self.email.strip():
            raise ValueError("The email can't be empty.")
        if not isinstance(self.passwordHash, str) or not self.passwordHash.strip():
            raise ValueError("The password can't be empty.")
        if not isinstance(self.firstName, str) or not self.firstName.strip():
            raise ValueError("The first name can't be empty.")
        if not isinstance(self.lastName, str) or not self.lastName.strip():
            raise ValueError("The last name can't be empty.")
        
