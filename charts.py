"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Chart Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

from pathlib import Path

import matplotlib.pyplot as plt

from logger import Logger


class Charts:
    """
    Professional Chart Manager
    """

    def __init__(self):

        self.chart_folder = Path("charts")

        self.chart_folder.mkdir(

            parents=True,

            exist_ok=True

        )

    # =====================================================
    # Save Chart
    # =====================================================

    def save_chart(self, name):

        file = self.chart_folder / name

        plt.savefig(

            file,

            dpi=300,

            bbox_inches="tight"

        )

        plt.close()

        Logger.success(

            f"Chart Saved : {file.name}"

        )

    # =====================================================
    # Score Bar Chart
    # =====================================================

    def score_chart(

        self,

        username,

        score,

        total

    ):

        plt.figure(figsize=(6,4))

        plt.bar(

            ["Score","Remaining"],

            [

                score,

                total-score

            ]

        )

        plt.title(

            f"{username} Quiz Score"

        )

        plt.ylabel("Marks")

        self.save_chart(

            f"{username}_score.png"

        )

    # =====================================================
    # Pie Chart
    # =====================================================

    def pie_chart(

        self,

        correct,

        wrong,

        skipped

    ):

        plt.figure(figsize=(6,6))

        plt.pie(

            [

                correct,

                wrong,

                skipped

            ],

            labels=[

                "Correct",

                "Wrong",

                "Skipped"

            ],

            autopct="%1.1f%%"

        )

        plt.title(

            "Quiz Result"

        )

        self.save_chart(

            "quiz_pie.png"

        )

    # =====================================================
    # Line Chart
    # =====================================================

    def progress_chart(

        self,

        scores

    ):

        plt.figure(figsize=(7,4))

        plt.plot(

            range(

                1,

                len(scores)+1

            ),

            scores,

            marker="o"

        )

        plt.title(

            "Quiz Progress"

        )

        plt.xlabel(

            "Quiz Number"

        )

        plt.ylabel(

            "Score"

        )

        plt.grid(True)

        self.save_chart(

            "progress.png"

        )

    # =====================================================
    # Comparison Chart
    # =====================================================

    def comparison_chart(

        self,

        score,

        average

    ):

        plt.figure(figsize=(6,4))

        plt.bar(

            [

                "Your Score",

                "Average"

            ],

            [

                score,

                average

            ]

        )

        plt.title(

            "Performance Comparison"

        )

        self.save_chart(

            "comparison.png"

        )

    # =====================================================
    # Display Information
    # =====================================================

    def info(self):

        print()

        print("=" * 60)

        print("Charts are saved inside the 'charts' folder.")

        print("=" * 60)