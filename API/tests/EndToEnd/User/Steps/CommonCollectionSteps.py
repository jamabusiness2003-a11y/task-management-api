from pytest_bdd import then, parsers

@then(parsers.parse("the return code is {code:d}"))
def return_code(response, code):
    assert response.status_code == code

@then(parsers.parse("the error message is \"{message}\""))
def verify_error_message(response, message):
    data = response.json()

    assert message in data.get("detail", "") 