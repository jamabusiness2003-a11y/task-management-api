from pytest_bdd import scenarios, given, when, then, parsers
from pathlib import Path
from tests.EndToEnd.User.DataTest.data import USERS, build_user
from copy import deepcopy
from datetime import datetime


scenarios_path = Path(__file__).parent / "Functionalities" / "RetrieveUsers.feature"
scenarios(str(scenarios_path))

@given(parsers.parse("an existing user with the identifier {id:d}"), target_fixture="user_data")
def prepare_existing_user(repo_test, id):
    user = build_user(id)
    created_user = repo_test.create(user)

    return deepcopy(created_user)

@when(parsers.parse("i retrieve the user with the identifier {id:d}"), target_fixture="response")
def retrieve_user_by_id(client, id):
    return client.get(f"/users/{id}")

@then(parsers.parse("the return code is {code:d}"))
def return_code(response, code):
    assert response.status_code == code

@then("the response contains the user's informations")
def verify_user_info(user_data, response):
    user_receive = response.json()

    received_datetime = datetime.fromisoformat(
        user_receive["createdAt"].replace("Z", "+00:00")
    )

    assert user_data.id == user_receive["id"]
    assert user_data.username == user_receive["username"]
    assert user_data.email == user_receive["email"]
    assert user_data.firstName == user_receive["firstName"]
    assert user_data.lastName == user_receive["lastName"]
    assert user_data.role.value == user_receive["role"]
    assert user_data.createdAt == received_datetime
    assert user_data.updatedAt == user_receive["updatedAt"]
    