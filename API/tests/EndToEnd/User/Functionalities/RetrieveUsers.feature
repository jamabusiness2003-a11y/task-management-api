Feature: Retrieve a user's details
    As an administrator, 
    I need to retrieve the details of a specific user
    So that I can review and manage his account.

    Scenario: Retrieve a user by his identifier
        Given an existing user with the identifier 10
        When i retrieve the user with the identifier 10
        Then the return code is 200
        And the response contains the user's informations