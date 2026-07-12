"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Achievement Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

from database import Database
from logger import Logger


class AchievementManager:
    """
    Professional Achievement Manager
    """

    def __init__(self):

        self.database = Database("data/achievements.json")

    # =====================================================
    # Load Achievements
    # =====================================================

    def load_data(self):

        return self.database.load_data()

    # =====================================================
    # Save Achievements
    # =====================================================

    def save_data(self, data):

        self.database.save_data(data)

    # =====================================================
    # Unlock Achievement
    # =====================================================

    def unlock(self, username, achievement):

        data = self.load_data()

        for user in data:

            if user["username"] == username:

                if achievement not in user["achievements"]:

                    user["achievements"].append(

                        achievement

                    )

                    self.save_data(data)

                    Logger.success(

                        f"{username} unlocked {achievement}"

                    )

                return

        data.append({

            "username": username,

            "achievements": [achievement]

        })

        self.save_data(data)

        Logger.success(

            f"{username} unlocked {achievement}"

        )

    # =====================================================
    # First Quiz
    # =====================================================

    def first_quiz(

        self,

        username

    ):

        self.unlock(

            username,

            "🎯 First Quiz"

        )

    # =====================================================
    # Perfect Score
    # =====================================================

    def perfect_score(

        self,

        username,

        score,

        total

    ):

        if score == total:

            self.unlock(

                username,

                "🏆 Perfect Score"

            )

    # =====================================================
    # Quiz Master
    # =====================================================

    def quiz_master(

        self,

        username,

        percentage

    ):

        if percentage >= 90:

            self.unlock(

                username,

                "👑 Quiz Master"

            )

    # =====================================================
    # XP Club
    # =====================================================

    def xp_club(

        self,

        username,

        xp

    ):

        if xp >= 100:

            self.unlock(

                username,

                "⭐ 100 XP Club"

            )

    # =====================================================
    # Elite Player
    # =====================================================

    def elite_player(

        self,

        username,

        level

    ):

        if level >= 5:

            self.unlock(

                username,

                "💎 Elite Player"

            )

    # =====================================================
    # Check All Achievements
    # =====================================================

    def check(

        self,

        username,

        result

    ):

        self.first_quiz(

            username

        )

        self.perfect_score(

            username,

            result["score"],

            result["score"] + result["wrong"] + result["skipped"]

        )

        self.quiz_master(

            username,

            result["percentage"]

        )

        self.xp_club(

            username,

            result["xp"]

        )

        self.elite_player(

            username,

            result["level"]

        )

    # =====================================================
    # Get Achievements
    # =====================================================

    def get(

        self,

        username

    ):

        data = self.load_data()

        for user in data:

            if user["username"] == username:

                return user["achievements"]

        return []

    # =====================================================
    # Display Achievements
    # =====================================================

    def display(

        self,

        username

    ):

        achievements = self.get(

            username

        )

        print()

        print("=" * 60)

        print("ACHIEVEMENTS")

        print("=" * 60)

        if not achievements:

            print("No Achievements Yet.")

        else:

            for achievement in achievements:

                print(achievement)

        print("=" * 60)

    # =====================================================
    # Total Achievements
    # =====================================================

    def total(

        self,

        username

    ):

        return len(

            self.get(username)

        )

    # =====================================================
    # Reset
    # =====================================================

    def reset(self):

        self.save_data([])

        Logger.warning(

            "Achievements Reset"

        )