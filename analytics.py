"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Analytics Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

from database import Database
from config import HISTORY_FILE
from logger import Logger


class Analytics:
    """
    Professional Analytics Manager
    """

    def __init__(self):

        self.database = Database(HISTORY_FILE)

    # =====================================================
    # Load History
    # =====================================================

    def load_history(self):

        return self.database.load_data()

    # =====================================================
    # Save History
    # =====================================================

    def save_history(self, history):

        self.database.save_data(history)

    # =====================================================
    # Add Quiz Record
    # =====================================================

    def add_record(

        self,

        username,

        score,

        percentage,

        result

    ):

        history = self.load_history()

        history.append({

            "username": username,

            "score": score,

            "percentage": percentage,

            "result": result

        })

        self.save_history(history)

        Logger.success(

            f"Analytics Updated : {username}"

        )

    # =====================================================
    # Total Quizzes
    # =====================================================

    def total_quizzes(self):

        return len(

            self.load_history()

        )

    # =====================================================
    # Highest Score
    # =====================================================

    def highest_score(self):

        history = self.load_history()

        if not history:

            return 0

        return max(

            record["score"]

            for record in history

        )

    # =====================================================
    # Lowest Score
    # =====================================================

    def lowest_score(self):

        history = self.load_history()

        if not history:

            return 0

        return min(

            record["score"]

            for record in history

        )

    # =====================================================
    # Average Score
    # =====================================================

    def average_score(self):

        history = self.load_history()

        if not history:

            return 0

        return round(

            sum(

                record["score"]

                for record in history

            ) / len(history),

            2

        )

    # =====================================================
    # Pass Count
    # =====================================================

    def total_pass(self):

        history = self.load_history()

        return sum(

            1

            for record in history

            if record["result"] == "PASS"

        )

    # =====================================================
    # Fail Count
    # =====================================================

    def total_fail(self):

        history = self.load_history()

        return sum(

            1

            for record in history

            if record["result"] == "FAIL"

        )

    # =====================================================
    # Pass Percentage
    # =====================================================

    def pass_percentage(self):

        total = self.total_quizzes()

        if total == 0:

            return 0

        return round(

            (self.total_pass() / total) * 100,

            2

        )

    # =====================================================
    # User History
    # =====================================================

    def user_history(

        self,

        username

    ):

        history = self.load_history()

        return [

            record

            for record in history

            if record["username"].lower()

            == username.lower()

        ]

    # =====================================================
    # Statistics
    # =====================================================

    def statistics(self):

        return {

            "total_quizzes": self.total_quizzes(),

            "highest_score": self.highest_score(),

            "lowest_score": self.lowest_score(),

            "average_score": self.average_score(),

            "pass": self.total_pass(),

            "fail": self.total_fail(),

            "pass_percentage": self.pass_percentage()

        }

    # =====================================================
    # Display Statistics
    # =====================================================

    def display_statistics(self):

        stats = self.statistics()

        print()

        print("=" * 70)

        print("QUIZ ANALYTICS")

        print("=" * 70)

        print(f"Total Quizzes   : {stats['total_quizzes']}")

        print(f"Highest Score   : {stats['highest_score']}")

        print(f"Lowest Score    : {stats['lowest_score']}")

        print(f"Average Score   : {stats['average_score']}")

        print(f"Pass            : {stats['pass']}")

        print(f"Fail            : {stats['fail']}")

        print(f"Pass Percentage : {stats['pass_percentage']} %")

        print("=" * 70)

    # =====================================================
    # Reset History
    # =====================================================

    def reset(self):

        self.save_history([])

        Logger.warning(

            "Analytics Reset"

        )