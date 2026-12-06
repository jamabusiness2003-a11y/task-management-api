from datetime import datetime, timezone
from app.DataAccess.Models.User import User, Role

USERS: list[User] = [
    User(
        username="SuperJam0192",
        email="pizza_man@gmail.com",
        password="$Dragon@8241",
        firstName="Merzon",
        lastName="Jamario",
        role=Role.ADMINISTRATER,
        createdAt=datetime(2022, 9, 12, 19, 10, 10, tzinfo=timezone.utc)
    ),
    User(
        username="VelocityVibe2323",
        email="shadow.runner89@gmail.com",
        password="Python#47Ab",
        firstName="Vance",
        lastName="Ethan",
        role=Role.SUPPORT_STAFF,
        createdAt=datetime(2023, 10, 12, 19, 17, 30, tzinfo=timezone.utc)
    ),
    User(
        username="PixelPioneer3244",
        email="bright.meadows42@outlook.com",
        password="Tiger!9362x",
        firstName="Montgomery",
        lastName="Clara",
        role=Role.REGISTERED_USER,
        createdAt=datetime(2023, 9, 12, 20, 10, 10, tzinfo=timezone.utc)
    ),
    User(
        username="LunarEcho24232",
        email="quantum.drift@yahoo.com",
        password="Secure$2026A",
        firstName="Mercer",
        lastName="Julian",
        role=Role.REGISTERED_USER,
        createdAt=datetime(2024, 4, 12, 9, 20, 10, tzinfo=timezone.utc)
    ),
    User(
        username="NeonNomad23234",
        email="cosmic.harbor17@proton.me",
        password="Coffee&51Blue",
        firstName="Rostova",
        lastName="Elena",
        role=Role.REGISTERED_USER,
        createdAt=datetime(2025, 6, 12, 12, 10, 10, tzinfo=timezone.utc)
    ),
]

def build_user(user_id: int) -> User:
    for index, user in enumerate(USERS, start=1):
        user.id = index * 10

    reference = next(
        user for user in USERS
        if user.id == user_id
    )

    return User(
        username=reference.username,
        email=reference.email,
        password=reference.password,
        firstName=reference.firstName,
        lastName=reference.lastName,
        role=reference.role,
        createdAt=reference.createdAt
    )