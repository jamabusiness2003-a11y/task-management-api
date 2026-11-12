from app.DataAccess.Repositories.UserRepository import UserRepository
from app.DataAccess.Models.User import User, Role
from app.Business.Exceptions.UserException import (
    UserNotFoundException,
    UserAlreadyExistsException
)
from app.Business.BusinessRules.UserRule import UserRule

class UserService:

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def retrieve_all_users(self):
        return self.user_repository.retrieve_all()

    def retrieve_user_by_id(self, user_id: int):
        user = self.user_repository.retrieve_by_id(user_id)

        if user is None:
            raise UserNotFoundException("User Not Found.")

        return user

    def create_user(self, username: str, email: str, passwordHash: str,
                    firstName: str, lastName: str):
        
        UserRule.validate_username(username)
        UserRule.validate_email(email)
        UserRule.validate_password(passwordHash)
        UserRule.validate_name(firstName, lastName)

        existingUsername = self.user_repository.retrieve_by_username(username)
        existingEmail = self.user_repository.retrieve_by_email(email)

        if existingUsername:
            raise UserAlreadyExistsException("User with the same username already exists.")
        
        if existingEmail:
            raise UserAlreadyExistsException("User with the same email already exists.")

        user = User(
            id=None,
            username=username,
            email=email,
            passwordHash=passwordHash,
            firstName=firstName,
            lastName=lastName,
            role=Role.REGISTERED_USER  
        )

        return self.user_repository.create(user)
