from app.DataAccess.memories_data import USERS
from app.DataAccess.Models.User import User

class UserRepository:

    def __init__(self):
        self._users = USERS
        self._next_id = 60

    def retrieve_all(self) -> list[User]:
        return self._users.copy()

    def retrieve_by_id(self, user_id: int) -> User | None:
        for user in self._users:
            if user.id == user_id:
                return user
        return None

    def retrieve_by_username(self, username: str) -> User | None:
        for user in self._users:
            if user.username == username:
                return user
        return None

    def retrieve_by_email(self, email: str) -> User | None:
        for user in self._users:
            if user.email == email:
                return user
        return None

    def create(self, user: User):
        user.id = self._next_id
        USERS.append(user)

        self._next_id += 10    
        return user
    