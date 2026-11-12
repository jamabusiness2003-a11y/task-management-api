import re

class UserRule:

    @staticmethod
    def validate_username(username: str):
        if not username.strip():
            raise ValueError("Username is required.")

    @staticmethod
    def validate_password(password: str):
        if not password.strip():
            raise ValueError("Password is required.")

    @staticmethod
    def validate_name(firstName: str, lastName: str):
        if not firstName.strip():
            raise ValueError("First name is required.")

        if not lastName.strip():
            raise ValueError("Last name is required.")
        
    @staticmethod
    def validate_email(email: str):
        if not email.strip():
            raise ValueError("Email is required.")

        pattern = r'[A-Za-z0-9]+@[\w]+\.[\w]+'

        if not re.match(pattern, email):
            raise ValueError("Email is invalid.")