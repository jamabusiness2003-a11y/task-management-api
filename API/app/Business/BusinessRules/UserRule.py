import re

class UserRule:

    @staticmethod
    def validate_username(username: str):
        if not username.strip():
            raise ValueError("Username is required.")

    @staticmethod
    def validate_password_format(password: str):
        if len(password) < 10:
            raise ValueError("Password must contain at least 10 characters.")

        if not re.search(r"[A-Z]", password):
            raise ValueError("Password must contain at least one uppercase letter.")

        if not re.search(r"[a-z]", password):
            raise ValueError("Password must contain at least one lowercase letter.")

        if not re.search(r"\d", password):
            raise ValueError("Password must contain at least one digit.")

        if not re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=]", password):
            raise ValueError("Password must contain at least one special character.")

        if re.search(r"\s", password):
            raise ValueError("Password must not contain whitespace.")
        
    @staticmethod
    def validate_email_format(email: str):

        pattern = r'[A-Za-z0-9]+@[\w]+\.[\w]+'

        if not re.match(pattern, email):
            raise ValueError("Email has an invalid format.")