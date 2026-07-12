"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Edition
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

import os

from quiz import Quiz


class QuizApplication:
    """
    Main Application
    """

    def __init__(self):

        self.quiz = Quiz()

    # =====================================================
    # Clear Screen
    # =====================================================

    def clear_screen(self):

        os.system(

            "cls" if os.name == "nt" else "clear"

        )

    # =====================================================
    # Header
    # =====================================================

    def header(self):

        print()

        print("=" * 70)

        print("      GENERAL KNOWLEDGE QUIZ PRO V9")

        print("=" * 70)

        print("Author  : Garvit Bansal")

        print("Edition : Enterprise Edition")

        print("=" * 70)

    # =====================================================
    # Main Menu
    # =====================================================

    def menu(self):

        print()

        print("1. Register")

        print("2. Login")

        print("3. Start Quiz")

        print("4. Leaderboard")

        print("5. Analytics")

        print("6. Achievements")

        print("7. Profile")

        print("8. Reports")

        print("9. Export Report")

        print("10. Backup Data")

        print("11. Admin Panel")

        print("12. About")

        print("13. Exit")

        print()

    # =====================================================
    # Dashboard
    # =====================================================

    def dashboard(self):

        self.clear_screen()

        self.header()

        self.menu()
        
        # =====================================================
    # Run Application
    # =====================================================

    def run(self):

        while True:

            self.dashboard()

            choice = input("Enter Choice : ").strip()

            # ---------------------------------------------
            # Register
            # ---------------------------------------------

            if choice == "1":

                self.quiz.register()

            # ---------------------------------------------
            # Login
            # ---------------------------------------------

            elif choice == "2":

                self.quiz.login()

            # ---------------------------------------------
            # Start Quiz
            # ---------------------------------------------

            elif choice == "3":

                self.quiz.start_quiz()

            # ---------------------------------------------
            # Leaderboard
            # ---------------------------------------------

            elif choice == "4":

                self.quiz.show_leaderboard()

            # ---------------------------------------------
            # Analytics
            # ---------------------------------------------

            elif choice == "5":

                self.quiz.show_analytics()

            # ---------------------------------------------
            # Achievements
            # ---------------------------------------------

            elif choice == "6":

                self.quiz.show_achievements()

            # ---------------------------------------------
            # User Profile
            # ---------------------------------------------

            elif choice == "7":

                self.quiz.show_profile()

            # ---------------------------------------------
            # View Report
            # ---------------------------------------------

            elif choice == "8":

                self.quiz.view_report()

            # ---------------------------------------------
            # Export Report
            # ---------------------------------------------

            elif choice == "9":

                self.quiz.export_report()

            # ---------------------------------------------
            # Backup
            # ---------------------------------------------

            elif choice == "10":

                self.quiz.backup_data()

            # ---------------------------------------------
            # Admin Panel
            # ---------------------------------------------

            elif choice == "11":

                self.quiz.open_admin()

            # ---------------------------------------------
            # About
            # ---------------------------------------------

            elif choice == "12":

                self.quiz.about()

            # ---------------------------------------------
            # Exit
            # ---------------------------------------------

            elif choice == "13":

                self.quiz.exit()

                break

            # ---------------------------------------------
            # Invalid Choice
            # ---------------------------------------------

            else:

                print("\nInvalid Choice.")

            input("\nPress Enter To Continue...")
            
        # =====================================================
    # Safe Run
    # =====================================================

    def safe_run(self):

        try:

            self.run()

        except KeyboardInterrupt:

            print()

            print("=" * 70)

            print("Application Closed By User")

            print("=" * 70)

        except FileNotFoundError as error:

            print()

            print("=" * 70)

            print("Required File Not Found")

            print(error)

            print("=" * 70)

        except PermissionError as error:

            print()

            print("=" * 70)

            print("Permission Denied")

            print(error)

            print("=" * 70)

        except Exception as error:

            print()

            print("=" * 70)

            print("Unexpected Error")

            print(error)

            print("=" * 70)

    # =====================================================
    # Welcome Screen
    # =====================================================

    def welcome(self):

        self.clear_screen()

        print()

        print("=" * 70)

        print("WELCOME TO")

        print("GENERAL KNOWLEDGE QUIZ PRO")

        print("Version 9.0 Enterprise Edition")

        print("=" * 70)

        print("Author : Garvit Bansal")

        print("=" * 70)

        input("\nPress Enter To Continue...")
# =====================================================
# Main Function
# =====================================================

def main():

    app = QuizApplication()

    app.welcome()

    app.safe_run()


# =====================================================
# Application Entry Point
# =====================================================

if __name__ == "__main__":

    main()                
    