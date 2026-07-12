"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Score Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

from config import (
    PASS_PERCENTAGE,
    GRADE_RULES,
    BADGES,
    XP_PER_CORRECT,
    XP_QUIZ_COMPLETION,
    XP_PERFECT_SCORE,
    LEVEL_XP
)


class ScoreManager:
    """
    Professional Score Manager
    """

    def __init__(self):

        self.start(0)

    # =====================================================
    # Start Quiz
    # =====================================================

    def start(self, total_questions):

        self.correct = 0
        self.wrong = 0
        self.skipped = 0
        self.total_questions = total_questions

    # =====================================================
    # Correct Answer
    # =====================================================

    def add_correct(self):

        self.correct += 1

    # =====================================================
    # Wrong Answer
    # =====================================================

    def add_wrong(self):

        self.wrong += 1

    # =====================================================
    # Skip Answer
    # =====================================================

    def add_skip(self):

        self.skipped += 1

    # =====================================================
    # Score
    # =====================================================

    def score(self):

        return self.correct

    # =====================================================
    # Percentage
    # =====================================================

    def percentage(self):

        if self.total_questions == 0:

            return 0

        return round(

            (self.correct / self.total_questions) * 100,

            2

        )

    # =====================================================
    # Accuracy
    # =====================================================

    def accuracy(self):

        attempted = self.correct + self.wrong

        if attempted == 0:

            return 0

        return round(

            (self.correct / attempted) * 100,

            2

        )

    # =====================================================
    # Pass / Fail
    # =====================================================

    def result(self):

        if self.percentage() >= PASS_PERCENTAGE:

            return "PASS"

        return "FAIL"

    # =====================================================
    # Grade
    # =====================================================

    def grade(self):

        percent = self.percentage()

        for mark, grade in sorted(

            GRADE_RULES.items(),

            reverse=True

        ):

            if percent >= mark:

                return grade

        return "F"

    # =====================================================
    # Badge
    # =====================================================

    def badge(self):

        percent = self.percentage()

        for mark, badge in sorted(

            BADGES.items(),

            reverse=True

        ):

            if percent >= mark:

                return badge

        return "🎯 Beginner"

    # =====================================================
    # XP
    # =====================================================

    def xp(self):

        xp = self.correct * XP_PER_CORRECT

        xp += XP_QUIZ_COMPLETION

        if self.correct == self.total_questions:

            xp += XP_PERFECT_SCORE

        return xp

    # =====================================================
    # Level
    # =====================================================

    def level(self):

        return (self.xp() // LEVEL_XP) + 1

    # =====================================================
    # Performance
    # =====================================================

    def performance(self):

        percent = self.percentage()

        if percent >= 90:

            return "Excellent"

        elif percent >= 75:

            return "Very Good"

        elif percent >= 60:

            return "Good"

        elif percent >= 40:

            return "Average"

        return "Needs Improvement"

    # =====================================================
    # Summary
    # =====================================================

    def summary(self):

        print()

        print("=" * 60)

        print("QUIZ SUMMARY")

        print("=" * 60)

        print(f"Correct Answers : {self.correct}")

        print(f"Wrong Answers   : {self.wrong}")

        print(f"Skipped         : {self.skipped}")

        print(f"Score           : {self.score()} / {self.total_questions}")

        print(f"Percentage      : {self.percentage()} %")

        print(f"Accuracy        : {self.accuracy()} %")

        print(f"Grade           : {self.grade()}")

        print(f"Result          : {self.result()}")

        print(f"XP Earned       : {self.xp()}")

        print(f"Level           : {self.level()}")

        print(f"Badge           : {self.badge()}")

        print(f"Performance     : {self.performance()}")

        print("=" * 60)

    # =====================================================
    # Dictionary
    # =====================================================

    def get_result(self):

        return {

            "correct": self.correct,

            "wrong": self.wrong,

            "skipped": self.skipped,

            "score": self.score(),

            "percentage": self.percentage(),

            "accuracy": self.accuracy(),

            "grade": self.grade(),

            "result": self.result(),

            "xp": self.xp(),

            "level": self.level(),

            "badge": self.badge(),

            "performance": self.performance()

        }