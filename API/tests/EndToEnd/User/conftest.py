import pytest 
from fastapi.testclient import TestClient

from app.main import app
from app.dependence import retrive_service
from app.DataAccess.Repositories.UserRepository import UserRepository
from app.Business.Services.UserService import UserService

@pytest.fixture
def repo_test():
    return UserRepository([])

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture(autouse=True)
def isolate_users_http(repo_test):
    service_test = UserService(repo_test)

    olds = dict(app.dependency_overrides)
    app.dependency_overrides[retrive_service] = lambda: service_test

    try:
        yield
    finally:
        app.dependency_overrides.clear()
        app.dependency_overrides.update(olds)