"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Authentication System
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

import hashlib

from database import Database
from config import USERS_FILE
from logger import Logger


class Authentication:
    """
    Authentication Manager
    """

    def __init__(self):

        self.database = Database(USERS_FILE)

    # =====================================================
    # Hash Password
    # =====================================================

    def hash_password(self, password):

        return hashlib.sha256(

            password.encode()

        ).hexdigest()

    # =====================================================
    # Register User
    # =====================================================

    def register(self, username, password):

        users = self.database.load_data()

        for user in users:

            if user["username"].lower() == username.lower():

                return False

        new_user = {

            "username": username,

            "password": self.hash_password(password),

            "highest_score": 0,

            "last_score": 0,

            "total_attempts": 0,

            "xp": 0,

            "level": 1

        }

        users.append(new_user)

        self.database.save_data(users)

        Logger.success(

            f"User Registered : {username}"

        )

        return True

    # =====================================================
    # Login
    # =====================================================

    def login(self, username, password):

        users = self.database.load_data()

        for user in users:

            if user["username"].lower() == username.lower():

                if user["password"] == self.hash_password(password):

                    Logger.success(

                        f"Login Success : {username}"

                    )

                    return user

        Logger.warning(

            f"Login Failed : {username}"

        )

        return None

    # =====================================================
    # Change Password
    # =====================================================

    def change_password(

        self,

        username,

        new_password

    ):

        users = self.database.load_data()

        for user in users:

            if user["username"].lower() == username.lower():

                user["password"] = self.hash_password(

                    new_password

                )

                self.database.save_data(users)

                Logger.success(

                    f"Password Changed : {username}"

                )

                return True

        return False

    # =====================================================
    # Delete User
    # =====================================================

    def delete_user(self, username):

        return self.database.delete(

            "username",

            username

        )