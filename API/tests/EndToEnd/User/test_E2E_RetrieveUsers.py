from pytest_bdd import scenarios, given, when, then, parsers
from pathlib import Path
from tests.EndToEnd.User.DataTest.data import USERS, build_user
from copy import deepcopy
from datetime import datetime

from tests.EndToEnd.User.Steps.CommonCollectionSteps import *
from tests.EndToEnd.User.Steps.CommonUserSteps import *

scenarios_path = Path(__file__).parent / "Functionalities" / "RetrieveUsers.feature"
scenarios(str(scenarios_path))

@given("users exist in the system", target_fixture="list_users")
def preprare_existing_users(repo_test):
    list_users = []

    for reference in USERS:
        if reference.id is not None:
            user = build_user(reference.id)
            repo_test.create(user)
            list_users.append(user)
            
    return list_users

@when("i retrieve the list of users", target_fixture="response")
def retrieve_users(client):
    return client.get("/users")

@when(parsers.parse("i retrieve the user with the identifier {id:d}"), target_fixture="response")
def retrieve_user_by_id(client, id):
    return client.get(f"/users/{id}")

@then("the response contains the list of all users")
def verify_list_users(response, list_users):
    users_receives = response.json()
    assert len(users_receives) == len(list_users)

    expects_by_id = {
        user.id: user
        for user in list_users
    }

    receives_by_id = {
        user["id"]: user
        for user in users_receives
    }

    assert len(receives_by_id) == len(users_receives)
    assert receives_by_id.keys() == expects_by_id.keys() 

    for user_id, user in expects_by_id.items():

        received_datetime = datetime.fromisoformat(
            receives_by_id[user_id]["createdAt"].replace("Z", "+00:00")
        )

        assert user.id == receives_by_id[user_id]["id"]
        assert user.username == receives_by_id[user_id]["username"]
        assert user.email == receives_by_id[user_id]["email"]
        assert user.firstName == receives_by_id[user_id]["firstName"]
        assert user.lastName == receives_by_id[user_id]["lastName"]
        assert user.role.value == receives_by_id[user_id]["role"]
        assert user.createdAt == received_datetime
        assert user.updatedAt == receives_by_id[user_id]["updatedAt"]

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
    