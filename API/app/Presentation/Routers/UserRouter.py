from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.responses import JSONResponse
from app.dependence import retrive_service
from app.Presentation.Schemas.UserSchema import (
    UserCreate,
    UserUpdate
)
from app.Presentation.Responses.UserResponse import UserResponse
from app.DataAccess.Models.User import User
from app.Business.Services.UserService import UserService
from app.Business.Exceptions.UserException import (
    UserNotFoundException,
    UsernameAlreadyExistsException,
    EmailAlreadyExistsException
)

def convert_to_response(user: User) -> UserResponse:

    if user.id is None:
        raise ValueError("Cannot create a response for an unregistered user.")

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
        username=dto.username,
        email=dto.email,
        password=dto.password,
        firstName=dto.firstName,
        lastName=dto.lastName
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
    except (UsernameAlreadyExistsException,
            EmailAlreadyExistsException) as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        ) from error
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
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

@router.put("/{user_id}", response_model=UserResponse)
def replaceUser(
    user_id: int,
    data: UserCreate,
    service: UserService = Depends(retrive_service)):
    try:
        user, created = service.replace_user(user_id, convert_to_model(data))
    except (UsernameAlreadyExistsException,
            EmailAlreadyExistsException) as error:        
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        ) from error
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        ) from error

    response = convert_to_response(user)
    return JSONResponse(
        content=response.model_dump(mode="json"),
        status_code=status.HTTP_201_CREATED if created else status.HTTP_200_OK
    )

@router.patch("/{user_id}", response_model=UserResponse)
def updateUser(
    user_id: int,
    new_user: UserUpdate,
    service: UserService = Depends(retrive_service)):
    try:
        modifications = new_user.model_dump(exclude_unset=True)
        return service.update_user(user_id, modifications)
    except (UsernameAlreadyExistsException,
            EmailAlreadyExistsException) as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        ) from error
    except UserNotFoundException as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        ) from error

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def deleteUser(
    user_id: int,
    service: UserService = Depends(retrive_service)):
    try:
        service.delete_user(user_id)
    except UserNotFoundException as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        ) from error