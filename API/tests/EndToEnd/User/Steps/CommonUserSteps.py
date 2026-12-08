from pytest_bdd import given, parsers
from copy import deepcopy
from tests.EndToEnd.User.DataTest.data import build_user
from app.DataAccess.Models.User import Role
from datetime import datetime

@given(parsers.parse("an existing user with the identifier {id:d}"), target_fixture="user_data")
def prepare_existing_user(repo_test, id):
    user = build_user(id)
    created_user = repo_test.create(user)

    return deepcopy(created_user)

@given(parsers.parse("an non-existing user with the identifier {id:d}"), target_fixture="no_user")
def preprare_non_existing_user(repo_test, id):
    user = repo_test.retrieve_by_id(id)
    assert user is None

    return deepcopy(user)

def format_date(date: str):
    return datetime.fromisoformat(
        date.replace("Z", "+00:00")
    )

def validate_user_info(user_expect, user_receive):
    fields = ["id", "username", "email", "firstName", 
              "lastName", "role", "createdAt", "updatedAt"]

    format_date = lambda date: datetime.fromisoformat(
        date.replace("Z", "+00:00")
    )

    for field in fields:
        if isinstance(user_expect, dict):
            expect = user_expect[field]
        else:
            expect = getattr(user_expect, field)

        receive = user_receive[field]

        if isinstance(expect, Role):
            assert receive == expect.value, f"Field: {field}"
        elif isinstance(expect, datetime):
            assert format_date(receive) == expect, f"Field {field}"
        else:
            assert receive == expect, f"Field {field}"

        