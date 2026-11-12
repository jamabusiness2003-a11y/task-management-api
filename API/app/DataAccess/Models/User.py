from enum import Enum
from datetime import datetime, timezone

class Role(Enum):
    REGISTERED_USER = "registered_user"
    ADMINISTRATER = "administrater"
    SUPPORT_STAFF = "support_staff"

class User:
    def __init__(
        self,
        id: int | None,
        username: str,
        email: str,
        passwordHash: str,
        firstName: str,
        lastName: str,
        role: Role,
        createdAt: datetime | None = None,
        updatedAt: datetime | None = None
    ):
        self.id = id 
        self.username = username
        self.email = email
        self.passwordHash = passwordHash
        self.firstName = firstName
        self.lastName = lastName
        self.role = role
        self.createdAt = createdAt or datetime.now(timezone.utc)
        self.updatedAt = updatedAt