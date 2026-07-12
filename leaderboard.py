"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Leaderboard Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

from database import Database
from config import LEADERBOARD_FILE
from logger import Logger


class LeaderBoard:
    """
    Professional Leaderboard Manager
    """

    def __init__(self):

        self.database = Database(LEADERBOARD_FILE)

    # =====================================================
    # Load Data
    # =====================================================

    def load_data(self):

        return self.database.load_data()

    # =====================================================
    # Save Data
    # =====================================================

    def save_data(self, data):

        self.database.save_data(data)

    # =====================================================
    # Add Score
    # =====================================================

    def add_score(self, username, score):

        data = self.load_data()

        found = False

        for player in data:

            if player["username"] == username:

                if score > player["score"]:

                    player["score"] = score

                found = True

                break

        if not found:

            data.append({

                "username": username,

                "score": score

            })

        data.sort(

            key=lambda x: x["score"],

            reverse=True

        )

        self.save_data(data)

        Logger.success(

            f"Leaderboard Updated : {username}"

        )

    # =====================================================
    # Display Leaderboard
    # =====================================================

    def display(self):

        data = self.load_data()

        print()

        print("=" * 70)

        print("LEADERBOARD")

        print("=" * 70)

        if not data:

            print("No Records Found.")

            return

        print(f"{'Rank':<8}{'Username':<25}{'Score'}")

        print("-" * 70)

        for rank, player in enumerate(

            data,

            start=1

        ):

            print(

                f"{rank:<8}"

                f"{player['username']:<25}"

                f"{player['score']}"

            )

        print("=" * 70)

    # =====================================================
    # User Rank
    # =====================================================

    def get_rank(self, username):

        data = self.load_data()

        for rank, player in enumerate(

            data,

            start=1

        ):

            if player["username"] == username:

                return rank

        return None

    # =====================================================
    # Top Three
    # =====================================================

    def top_three(self):

        return self.load_data()[:3]

    # =====================================================
    # Statistics
    # =====================================================

    def statistics(self):

        data = self.load_data()

        if not data:

            return {

                "players": 0,

                "highest": 0,

                "average": 0

            }

        return {

            "players": len(data),

            "highest": max(

                player["score"]

                for player in data

            ),

            "average": round(

                sum(

                    player["score"]

                    for player in data

                ) / len(data),

                2

            )

        }

    # =====================================================
    # Reset
    # =====================================================

    def reset(self):

        self.save_data([])

        Logger.warning(

            "Leaderboard Reset"

        )