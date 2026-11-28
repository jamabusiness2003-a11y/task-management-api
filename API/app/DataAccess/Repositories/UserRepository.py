from app.DataAccess.Models.User import User
from typing import Optional

class UserRepository:

    def __init__(self, users: Optional[list[User]] = None):
        self._users = users if users is not None else []
        self._next_id = 60

    def retrieve_all(self) -> list[User]:
        return self._users.copy()

    def retrieve_by_id(self, user_id: int) -> Optional[User]:
        for user in self._users:
            if user.id == user_id:
                return user
        return None

    def retrieve_by_username(self, username: str) -> Optional[User]:
        for user in self._users:
            if user.username == username:
                return user
        return None

    def retrieve_by_email(self, email: str) -> Optional[User]:
        for user in self._users:
            if user.email == email:
                return user
        return None

    def create(self, user: User) -> User:
        user.id = self._next_id
        self._users.append(user)
        self._next_id += 10    
        return user
    