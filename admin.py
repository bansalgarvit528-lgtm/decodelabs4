"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Admin Panel
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

from user import UserManager
from leaderboard import LeaderBoard
from analytics import Analytics
from achievement import AchievementManager
from backup import BackupManager
from logger import Logger


class Admin:
    """
    Enterprise Admin Panel
    """

    def __init__(self):

        self.users = UserManager()

        self.leaderboard = LeaderBoard()

        self.analytics = Analytics()

        self.achievement = AchievementManager()

        self.backup = BackupManager()

    # =====================================================
    # Dashboard
    # =====================================================

    def dashboard(self):

        print()

        print("=" * 70)

        print("ADMIN DASHBOARD")

        print("=" * 70)

        print("1. View Users")

        print("2. View Leaderboard")

        print("3. View Analytics")

        print("4. View Achievements")

        print("5. Backup Data")

        print("6. View Backups")

        print("7. Reset Leaderboard")

        print("8. Reset Analytics")

        print("9. Exit")

        print("=" * 70)

    # =====================================================
    # Start
    # =====================================================

    def start(self):

        while True:

            self.dashboard()

            choice = input(

                "Enter Choice : "

            )

            if choice == "1":

                self.users.display_all_users()

            elif choice == "2":

                self.leaderboard.display()

            elif choice == "3":

                self.analytics.display_statistics()

            elif choice == "4":

                username = input(

                    "Username : "

                )

                self.achievement.display(

                    username

                )

            elif choice == "5":

                self.backup.create_backup()

            elif choice == "6":

                self.backup.display_backups()

            elif choice == "7":

                confirm = input(

                    "Reset Leaderboard (y/n): "

                )

                if confirm.lower() == "y":

                    self.leaderboard.reset()

            elif choice == "8":

                confirm = input(

                    "Reset Analytics (y/n): "

                )

                if confirm.lower() == "y":

                    self.analytics.reset()

            elif choice == "9":

                Logger.success(

                    "Admin Panel Closed"

                )

                break

            else:

                print(

                    "\nInvalid Choice."

                )