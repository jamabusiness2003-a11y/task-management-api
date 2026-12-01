from app.DataAccess.Repositories.UserRepository import UserRepository
from app.DataAccess.Models.User import User
from app.Business.Exceptions.UserException import (
    UserNotFoundException,
    EmailAlreadyExistsException,
    UsernameAlreadyExistsException
)
from app.Business.BusinessRules.UserRule import UserRule
from typing import Optional
from dataclasses import replace
from datetime import datetime, timezone

#import bcrypt

class UserService:

    def __init__(self, user_repository: Optional[UserRepository] = None):
        self._user_repository = user_repository if user_repository is not None else UserRepository()
    """
    @staticmethod
    def _password_hashing(password: str) -> str:
        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt(rounds=14)
        )
        return password_hash.decode("utf-8")
    """
    def retrieve_all_users(self):
        return self._user_repository.retrieve_all()

    def retrieve_user_by_id(self, user_id: int):
        user = self._user_repository.retrieve_by_id(user_id)

        if user is None:
            raise UserNotFoundException("User Not Found.")

        return user

    def create_user(self, user: User) -> User:
        
        UserRule.validate_email_format(user.email)
        UserRule.validate_password_format(user.password)

        existingUsername = self._user_repository.retrieve_by_username(user.username)
        existingEmail = self._user_repository.retrieve_by_email(user.email)

        if existingUsername is not None:
            raise UsernameAlreadyExistsException("User with the same username already exists.")
        if existingEmail is not None:
            raise EmailAlreadyExistsException("User with the same email already exists.")

        #user.password = self._password_hashing(user.password)

        return self._user_repository.create(user)

    def replace_user(self, user_id: int, user: User) -> tuple[User, bool]:

        UserRule.validate_email_format(user.email)
        UserRule.validate_password_format(user.password)

        user.id = user_id

        unique_username = self._user_repository.retrieve_by_username(user.username)
        unique_email = self._user_repository.retrieve_by_email(user.email)

        if unique_username is not None and unique_username.id != user_id:
            raise UsernameAlreadyExistsException("User with the same username already exists.")
        if unique_email is not None and unique_email.id != user_id:
            raise EmailAlreadyExistsException("User with the same email already exists.")

        existing = self._user_repository.retrieve_by_id(user_id)

        if existing is None:
            return self._user_repository.create(user), True
        return self._user_repository.replace(user), False

    def update_user(self, user_id: int, modifications: dict) -> User:

        existing = self._user_repository.retrieve_by_id(user_id)

        if existing is None:
            raise UserNotFoundException("User Not Found.")

        user_modify = replace(existing, **modifications)

        user_modify.id = existing.id

        user_modify.updatedAt = datetime.now(timezone.utc)

        unique_username = self._user_repository.retrieve_by_username(user_modify.username)
        unique_email = self._user_repository.retrieve_by_email(user_modify.email)

        if unique_username is not None and unique_username.id != user_id:
            raise UsernameAlreadyExistsException("User with the same username already exists.")
        if unique_email is not None and unique_email.id != user_id:
            raise EmailAlreadyExistsException("User with the same email already exists.")

        return self._user_repository.update(user_modify)

    def delete_user(self, user_id: int) -> None:
        self.retrieve_user_by_id(user_id)
        self._user_repository.delete(user_id)