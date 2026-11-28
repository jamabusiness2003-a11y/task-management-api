from fastapi import APIRouter, HTTPException, status, Depends
from app.dependence import retrive_service
from app.Presentation.Schemas.UserSchema import UserCreate
from app.Presentation.Responses.UserResponse import UserResponse
from app.DataAccess.Models.User import User
from app.Business.Services.UserService import UserService
from app.Business.Exceptions.UserException import (
    UserNotFoundException,
    UserIdAlreadyExistsException,
    UsernameAlreadyExistsException,
    EmailAlreadyExistsException
)

def convert_to_response(user: User) -> UserResponse:
    return UserResponse(
        id=user.id,
        username=user.username,
        email=user.email,
        firstName=user.firstName,
        lastName=user.lastName,
        role=user.role,
        createdAt=user.createdAt,
        updatedAt=user.updatedAt
    )

def convert_to_model(dto: UserCreate) -> User:
    return User(
        id=dto.id,
        username=dto.username,
        email=dto.email,
        passwordHash=dto.passwordHash,
        firstName=dto.firstName,
        lastName=dto.lastName,
        role=dto.role,
        createdAt=dto.createdAt,
        updatedAt=dto.updatedAt
    )

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", response_model=list[UserResponse])
def retrieveUsers(service: UserService = Depends(retrive_service)):
    return service.retrieve_all_users()

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def createUser(
    data: UserCreate,
    service: UserService = Depends(retrive_service)):
    try:
        return service.create_user(convert_to_model(data))
    except (UserIdAlreadyExistsException,
            UsernameAlreadyExistsException,
            EmailAlreadyExistsException) as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        ) from error

@router.get("/{user_id}", response_model=UserResponse)
def retrieveUserById(
    user_id: int,
    service: UserService = Depends(retrive_service)):
    try:
        return service.retrieve_user_by_id(user_id)
    except UserNotFoundException as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=str(error)
        ) from error