from fastapi import APIRouter, HTTPException, status
from app.Presentation.Schemas.UserSchema import UserCreate
from app.Presentation.Responses.UserResponse import UserResponse
from app.DataAccess.memories_data import USERS
from app.DataAccess.Repositories.UserRepository import UserRepository
from app.Business.Services.UserService import UserService
from app.Business.Exceptions.UserException import (
    UserNotFoundException,
    UserAlreadyExistsException
)

router = APIRouter(prefix="/users", tags=["Users"])

service = UserService(UserRepository())

@router.get("/", response_model=list[UserResponse], status_code=status.HTTP_200_OK)
def retrieveUsers():
    return service.retrieve_all_users()

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def createUser(data: UserCreate):
    try:
        return service.create_user(
            username=data.username,
            email=data.email,
            passwordHash=data.passwordHash,
            firstName=data.firstName,
            lastName=data.lastName
        )
    except UserAlreadyExistsException as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )

@router.get("/{user_id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
def retrieveUserById(user_id: int):
    try:
        user = service.retrieve_user_by_id(user_id)
        return user
    except UserNotFoundException as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=str(error)
        )