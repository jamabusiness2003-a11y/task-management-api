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
        return next((user for user in self._users if user.id == user_id), None)

    def retrieve_by_username(self, username: str) -> Optional[User]:
        return next((user for user in self._users if user.username == username), None)

    def retrieve_by_email(self, email: str) -> Optional[User]:
        return next((user for user in self._users if user.email == email), None)

    def create(self, user: User) -> User:
        user.id = next(self._id_counter)
        self._users.append(user)
        return user

    def replace(self, user: User) -> User:
        for index, existing in enumerate(self._users):
            if existing.id == user.id:
                self._users[index] = user
                return user
        raise ValueError("User missing from storage at time of replacement.")

    def update(self, user: User) -> User:
        for index, existing in enumerate(self._users):
            if existing.id == user.id:
                self._users[index] = user
                return user
        raise ValueError("User missing from storage at time of modification.")

    def delete(self, user_id: int) -> None:
        for index, existing in enumerate(self._users):
            if existing.id == user_id:
                self._users.pop(index)
                return
        raise ValueError("User missing from storage at time of deletion.")
            