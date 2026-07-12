"""
=========================================================
General Knowledge Quiz Pro
Version : 9.0 Enterprise Edition

Author  : Garvit Bansal
=========================================================
Input Validation Module
=========================================================
"""

import re


class Validator:
    """
    Centralized validation class.
    All input validation should be performed here.
    """

    # --------------------------------------------------
    # Username
    # --------------------------------------------------

    @staticmethod
    def validate_username(username: str):

        username = username.strip()

        if len(username) < 3:
            return False, "Username must contain at least 3 characters."

        if len(username) > 20:
            return False, "Username cannot exceed 20 characters."

        if not re.fullmatch(r"[A-Za-z0-9_]+", username):
            return False, (
                "Username may contain only letters, numbers, and underscores."
            )

        return True, "Valid username."

    # --------------------------------------------------
    # Password
    # --------------------------------------------------

    @staticmethod
    def validate_password(password: str):

        if len(password) < 6:
            return False, "Password must contain at least 6 characters."

        if not re.search(r"[A-Z]", password):
            return False, "Password must contain at least one uppercase letter."

        if not re.search(r"[a-z]", password):
            return False, "Password must contain at least one lowercase letter."

        if not re.search(r"\d", password):
            return False, "Password must contain at least one digit."

        return True, "Valid password."

    # --------------------------------------------------
    # Email
    # --------------------------------------------------

    @staticmethod
    def validate_email(email: str):

        pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

        if re.fullmatch(pattern, email):
            return True, "Valid email."

        return False, "Invalid email address."

    # --------------------------------------------------
    # Age
    # --------------------------------------------------

    @staticmethod
    def validate_age(age):

        try:
            age = int(age)

        except ValueError:
            return False, "Age must be a number."

        if age < 5:
            return False, "Age must be at least 5."

        if age > 100:
            return False, "Age cannot exceed 100."

        return True, "Valid age."

    # --------------------------------------------------
    # Mobile Number
    # --------------------------------------------------

    @staticmethod
    def validate_mobile(number: str):

        if re.fullmatch(r"[6-9]\d{9}", number):
            return True, "Valid mobile number."

        return False, "Invalid Indian mobile number."

    # --------------------------------------------------
    # Quiz Answer
    # --------------------------------------------------

    @staticmethod
    def validate_option(option: str):

        option = option.strip().upper()

        if option in ("A", "B", "C", "D"):
            return True, option

        return False, "Choose A, B, C or D."

    # --------------------------------------------------
    # Menu Choice
    # --------------------------------------------------

    @staticmethod
    def validate_choice(choice, minimum, maximum):

        try:
            choice = int(choice)

        except ValueError:
            return False, "Enter a valid number."

        if minimum <= choice <= maximum:
            return True, choice

        return False, f"Choose a value between {minimum} and {maximum}."

    # --------------------------------------------------
    # Positive Integer
    # --------------------------------------------------

    @staticmethod
    def validate_positive_integer(value):

        try:
            value = int(value)

        except ValueError:
            return False, "Enter a valid number."

        if value <= 0:
            return False, "Number must be greater than zero."

        return True, value

    # --------------------------------------------------
    # Non-empty Text
    # --------------------------------------------------

    @staticmethod
    def validate_text(text: str):

        if text.strip():
            return True, text.strip()

        return False, "Input cannot be empty."