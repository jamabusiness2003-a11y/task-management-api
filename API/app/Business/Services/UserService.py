from app.DataAccess.Repositories.UserRepository import UserRepository
from app.DataAccess.Models.User import User
from app.Business.Exceptions.UserException import (
    UserNotFoundException,
    EmailAlreadyExistsException,
    UsernameAlreadyExistsException
)
from app.Business.BusinessRules.UserRule import UserRule
from typing import Optional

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
