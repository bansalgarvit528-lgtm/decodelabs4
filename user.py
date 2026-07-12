"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise User Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

from datetime import datetime

from database import Database
from config import USERS_FILE
from logger import Logger


class UserManager:
    """
    Professional User Manager
    """

    def __init__(self):

        self.database = Database(USERS_FILE)

    # =====================================================
    # Load Users
    # =====================================================

    def load_users(self):

        return self.database.load_data()

    # =====================================================
    # Save Users
    # =====================================================

    def save_users(self, users):

        self.database.save_data(users)

    # =====================================================
    # Get User
    # =====================================================

    def get_user(self, username):

        users = self.load_users()

        for user in users:

            if user["username"].lower() == username.lower():

                return user

        return None

    # =====================================================
    # User Exists
    # =====================================================

    def exists(self, username):

        return self.get_user(username) is not None

    # =====================================================
    # Update Quiz Score
    # =====================================================

    def update_score(

        self,

        username,

        score

    ):

        users = self.load_users()

        for user in users:

            if user["username"].lower() == username.lower():

                user["last_score"] = score

                user["total_attempts"] += 1

                if score > user["highest_score"]:

                    user["highest_score"] = score

                user["xp"] += score * 10

                user["level"] = (user["xp"] // 500) + 1

                user["last_played"] = datetime.now().strftime(

                    "%d-%m-%Y %H:%M"

                )

                break

        self.save_users(users)

        Logger.success(

            f"Score Updated : {username}"

        )

    # =====================================================
    # Display Profile
    # =====================================================

    def display_profile(

        self,

        username

    ):

        user = self.get_user(username)

        if not user:

            print()

            print("User Not Found.")

            return

        print()

        print("=" * 60)

        print("USER PROFILE")

        print("=" * 60)

        print(f"Username        : {user['username']}")

        print(f"Highest Score   : {user['highest_score']}")

        print(f"Last Score      : {user['last_score']}")

        print(f"Attempts        : {user['total_attempts']}")

        print(f"XP              : {user['xp']}")

        print(f"Level           : {user['level']}")

        print(f"Last Played     : {user.get('last_played','-')}")

        print("=" * 60)

    # =====================================================
    # Delete User
    # =====================================================

    def delete_user(

        self,

        username

    ):

        deleted = self.database.delete(

            "username",

            username

        )

        if deleted:

            Logger.warning(

                f"User Deleted : {username}"

            )

        return deleted

    # =====================================================
    # Total Users
    # =====================================================

    def total_users(self):

        return self.database.count()

    # =====================================================
    # Statistics
    # =====================================================

    def statistics(self):

        users = self.load_users()

        if not users:

            return {

                "users": 0,

                "highest": 0,

                "average": 0

            }

        highest = max(

            user["highest_score"]

            for user in users

        )

        average = round(

            sum(

                user["highest_score"]

                for user in users

            ) / len(users),

            2

        )

        return {

            "users": len(users),

            "highest": highest,

            "average": average

        }

    # =====================================================
    # Display All Users
    # =====================================================

    def display_all_users(self):

        users = self.load_users()

        print()

        print("=" * 80)

        print("REGISTERED USERS")

        print("=" * 80)

        if not users:

            print("No Users Found.")

            return

        print(

            f"{'Username':<20}"

            f"{'Highest':<10}"

            f"{'Attempts':<10}"

            f"{'XP':<10}"

            f"{'Level'}"

        )

        print("-" * 80)

        for user in users:

            print(

                f"{user['username']:<20}"

                f"{user['highest_score']:<10}"

                f"{user['total_attempts']:<10}"

                f"{user['xp']:<10}"

                f"{user['level']}"

            )

        print("=" * 80)