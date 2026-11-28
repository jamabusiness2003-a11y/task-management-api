from app.DataAccess.Repositories.UserRepository import UserRepository
from app.DataAccess.Models.User import User
from app.Business.Exceptions.UserException import (
    UserNotFoundException,
    EmailAlreadyExistsException,
    UserIdAlreadyExistsException,
    UsernameAlreadyExistsException
)
from app.Business.BusinessRules.UserRule import UserRule
from typing import Optional

class UserService:

    def __init__(self, user_repository: Optional[UserRepository] = None):
        self._user_repository = user_repository if user_repository is not None else UserRepository()

    def retrieve_all_users(self):
        return self._user_repository.retrieve_all()

    def retrieve_user_by_id(self, user_id: int):
        user = self._user_repository.retrieve_by_id(user_id)

        if user is None:
            raise UserNotFoundException("User Not Found.")

        return user

    def create_user(self, user: User) -> User:
        
        UserRule.validate_email_format(user.email)

        existingUser = self._user_repository.retrieve_by_id(user.id)
        existingUsername = self._user_repository.retrieve_by_username(user.username)
        existingEmail = self._user_repository.retrieve_by_email(user.email)

        if existingUser is not None:
            raise UserIdAlreadyExistsException("User with the same identifier already exists.")
        if existingUsername is not None:
            raise UsernameAlreadyExistsException("User with the same username already exists.")
        if existingEmail is not None:
            raise EmailAlreadyExistsException("User with the same email already exists.")

        return self._user_repository.create(user)
