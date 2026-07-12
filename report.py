"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Report Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

from datetime import datetime


class Report:
    """
    Professional Report Manager
    """

    def __init__(self):

        pass

    # =====================================================
    # Generate Report
    # =====================================================

    def generate(

        self,

        username,

        result

    ):

        report = {

            "Username": username,

            "Date": datetime.now().strftime(

                "%d-%m-%Y %H:%M:%S"

            ),

            "Correct": result["correct"],

            "Wrong": result["wrong"],

            "Skipped": result["skipped"],

            "Score": result["score"],

            "Percentage": result["percentage"],

            "Accuracy": result["accuracy"],

            "Grade": result["grade"],

            "Result": result["result"],

            "XP": result["xp"],

            "Level": result["level"],

            "Badge": result["badge"],

            "Performance": result["performance"]

        }

        return report

    # =====================================================
    # Display Report
    # =====================================================

    def display(

        self,

        report

    ):

        print()

        print("=" * 70)

        print("QUIZ REPORT")

        print("=" * 70)

        for key, value in report.items():

            print(f"{key:<15}: {value}")

        print("=" * 70)

    # =====================================================
    # Save Report
    # =====================================================

    def save(

        self,

        report,

        filename

    ):

        with open(

            filename,

            "w",

            encoding="utf-8"

        ) as file:

            for key, value in report.items():

                file.write(

                    f"{key} : {value}\n"

                )

    # =====================================================
    # Print Summary
    # =====================================================

    def summary(

        self,

        report

    ):

        print()

        print("=" * 60)

        print("SUMMARY")

        print("=" * 60)

        print(

            f"Score      : {report['Score']}"

        )

        print(

            f"Grade      : {report['Grade']}"

        )

        print(

            f"Percentage : {report['Percentage']}"

        )

        print(

            f"Result     : {report['Result']}"

        )

        print("=" * 60)