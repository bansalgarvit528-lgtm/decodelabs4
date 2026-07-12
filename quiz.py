"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Quiz Engine
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

from authentication import Authentication
from question import QuestionManager
from score import ScoreManager
from leaderboard import LeaderBoard
from analytics import Analytics
from achievement import AchievementManager
from report import Report
from charts import Charts
from export import ExportManager
from timer import Timer

from config import QUESTION_FILE


class Quiz:

    def __init__(self):

        self.auth = Authentication()

        self.question_manager = QuestionManager(
            QUESTION_FILE
        )

        self.score = ScoreManager()

        self.leaderboard = LeaderBoard()

        self.analytics = Analytics()

        self.achievement = AchievementManager()

        self.report = Report()

        self.chart = Charts()

        self.export = ExportManager()

        self.timer = Timer(30)

        self.current_user = None

    # =====================================================
    # Register
    # =====================================================

    def register(self):

        print()

        print("=" * 60)

        print("USER REGISTRATION")

        print("=" * 60)

        username = input("Username : ")

        password = input("Password : ")

        success = self.auth.register(

            username,

            password

        )

        if success:

            print("\nRegistration Successful.")

        else:

            print("\nRegistration Failed.")

    # =====================================================
    # Login
    # =====================================================

    def login(self):

        print()

        print("=" * 60)

        print("USER LOGIN")

        print("=" * 60)

        username = input("Username : ")

        password = input("Password : ")

        user = self.auth.login(

            username,

            password

        )

        if user:

            self.current_user = username

            print(

                "\nWelcome",

                username

            )

            return True

        print("\nInvalid Credentials")

        return False

    # =====================================================
    # Logout
    # =====================================================

    def logout(self):

        self.current_user = None

        print("\nLogged Out Successfully.")

    # =====================================================
    # Start Quiz
    # =====================================================

    def start_quiz(self):

        if self.current_user is None:

            print("\nPlease Login First.")

            return

        questions = self.question_manager.get_random_questions(10)

        self.score.start(len(questions))

        print()

        print("=" * 70)

        print("QUIZ STARTED")

        print("=" * 70)

        for number, question in enumerate(

            questions,

            start=1

        ):

            print()

            print(f"Question {number}")

            print("-" * 70)

            print(question["question"])

            print()

            for option in question["options"]:

                print(option)

            self.timer.reset()

            self.timer.start()

            answer = input("\nAnswer : ").strip().upper()

            self.timer.stop()

            if self.timer.is_timeout():

                print("Time Out!")

                self.score.add_skip()

                continue

            if answer == question["answer"]:

                print("Correct!")

                self.score.add_correct()

            elif answer == "":

                self.score.add_skip()

            else:

                print("Wrong!")

                self.score.add_wrong()

        self.finish_quiz()
        
        # =====================================================
    # Finish Quiz
    # =====================================================

    def finish_quiz(self):

        print()

        print("=" * 70)

        print("QUIZ COMPLETED")

        print("=" * 70)

        # Display Quiz Summary
        self.score.summary()

        # Get Result Dictionary
        result = self.score.get_result()

        # Update Leaderboard
        self.leaderboard.add_score(

            self.current_user,

            result["score"]

        )

        # Update Analytics
        self.analytics.add_record(

            self.current_user,

            result["score"],

            result["percentage"],

            result["result"]

        )

        # Unlock Achievements
        self.achievement.check(

            self.current_user,

            result

        )

        # Generate Report
        report = self.report.generate(

            self.current_user,

            result

        )

        self.report.display(

            report

        )

        # Save Report
        self.report.save(

            report,

            f"reports/{self.current_user}_report.txt"

        )

        # Export Report
        self.export.export_json(

            f"{self.current_user}_report",

            report

        )

        self.export.export_txt(

            f"{self.current_user}_report",

            report

        )

        # Create Charts
        total_questions = (

            result["correct"]

            +

            result["wrong"]

            +

            result["skipped"]

        )

        self.chart.score_chart(

            self.current_user,

            result["score"],

            total_questions

        )

        self.chart.pie_chart(

            result["correct"],

            result["wrong"],

            result["skipped"]

        )

        print()

        print("Quiz data saved successfully.")

    # =====================================================
    # Show Leaderboard
    # =====================================================

    def show_leaderboard(self):

        self.leaderboard.display()

    # =====================================================
    # Show Analytics
    # =====================================================

    def show_analytics(self):

        self.analytics.display_statistics()

    # =====================================================
    # Show Achievements
    # =====================================================

    def show_achievements(self):

        if self.current_user is None:

            print("\nPlease Login First.")

            return

        self.achievement.display(

            self.current_user

        )

    # =====================================================
    # Show Profile
    # =====================================================

    def show_profile(self):

        if self.current_user is None:

            print("\nPlease Login First.")

            return

        print()

        print("=" * 60)

        print("USER PROFILE")

        print("=" * 60)

        print(

            "Username :",

            self.current_user

        )

        print(

            "Rank :",

            self.leaderboard.get_rank(

                self.current_user

            )

        )

        print(

            "Achievements :",

            self.achievement.total(

                self.current_user

            )

        )

        print("=" * 60)
        
        # =====================================================
    # View Reports
    # =====================================================

    def view_report(self):

        if self.current_user is None:

            print("\nPlease Login First.")
            return

        report_file = f"reports/{self.current_user}_report.txt"

        try:

            with open(

                report_file,

                "r",

                encoding="utf-8"

            ) as file:

                print()

                print("=" * 70)

                print("QUIZ REPORT")

                print("=" * 70)

                print(file.read())

                print("=" * 70)

        except FileNotFoundError:

            print("\nNo Report Found.")

    # =====================================================
    # Export Report
    # =====================================================

    def export_report(self):

        if self.current_user is None:

            print("\nPlease Login First.")
            return

        report_file = f"reports/{self.current_user}_report.txt"

        try:

            with open(

                report_file,

                "r",

                encoding="utf-8"

            ) as file:

                content = file.read()

            self.export.export_txt(

                f"{self.current_user}_export",

                content

            )

            print("\nReport Exported Successfully.")

        except FileNotFoundError:

            print("\nNo Report Found.")

    # =====================================================
    # Backup Data
    # =====================================================

    def backup_data(self):

        from backup import BackupManager

        backup = BackupManager()

        backup.create_backup()

        print("\nBackup Created Successfully.")

    # =====================================================
    # Open Admin Panel
    # =====================================================

    def open_admin(self):

        password = input(

            "\nAdmin Password : "

        )

        if password != "admin123":

            print("\nAccess Denied.")

            return

        from admin import Admin

        admin = Admin()

        admin.start()

    # =====================================================
    # Reset Current Quiz
    # =====================================================

    def reset_quiz(self):

        self.score.start(0)

        print("\nQuiz Reset Successfully.")

    # =====================================================
    # About Project
    # =====================================================

    def about(self):

        print()

        print("=" * 70)

        print("GENERAL KNOWLEDGE QUIZ PRO")

        print("=" * 70)

        print("Version : 9.0 Enterprise Edition")

        print("Author  : Garvit Bansal")

        print("Language: Python")

        print("Database: JSON")

        print("Architecture: Modular OOP")

        print("=" * 70)

    # =====================================================
    # Exit
    # =====================================================

    def exit(self):

        print()

        print("=" * 70)

        print("Thank You For Using")

        print("General Knowledge Quiz Pro")

        print("=" * 70)        