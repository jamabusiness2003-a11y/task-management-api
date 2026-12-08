Feature: Retrieve a user's details
    As an administrator, 
    I need to retrieve the details of a specific user
    So that I can review and manage his account.

    Scenario: Retrieve a existent user by his identifier
        Given an existing user with the identifier 10
        When i retrieve the user with the identifier 10
        Then the return code is 200
        And the response contains the user's informations

    Scenario: Refuse to retrieve a non-existent user by his identifier
        Given an non-existing user with the identifier 999
        When i retrieve the user with the identifier 999
        Then the return code is 404
        And the error message is "User Not Found."
    
    Scenario: Retrieve the list of all users
        Given users exist in the system
        When i retrieve the list of users
        Then the return code is 200
        And the response contains the list of all users