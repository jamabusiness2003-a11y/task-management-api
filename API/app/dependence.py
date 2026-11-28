from app.DataAccess.Repositories.UserRepository import UserRepository
from app.DataAccess.memories_data import USERS
from app.Business.Services.UserService import UserService

_repo_application = UserRepository(USERS)

def retrieve_repository() -> UserRepository:
    return _repo_application

def retrive_service() -> UserService:
    return UserService(retrieve_repository())