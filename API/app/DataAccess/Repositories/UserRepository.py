from app.DataAccess.Models.User import User
from typing import Optional
from itertools import count

class UserRepository:

    def __init__(self, users: Optional[list[User]] = None):
        self._users = users if users is not None else []

        self._id_counter = count(start=10, step=10)

        for user in self._users:
            if user.id is None:
                user.id = next(self._id_counter)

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
        user.id = next(self._id_counter)
        self._users.append(user)
        return user
    