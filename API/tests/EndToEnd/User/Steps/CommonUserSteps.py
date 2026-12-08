from pytest_bdd import given, parsers
from copy import deepcopy
from tests.EndToEnd.User.DataTest.data import build_user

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