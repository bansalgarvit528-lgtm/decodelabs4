"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Question Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

import json
import random
from pathlib import Path

from logger import Logger


class QuestionManager:
    """
    Professional Question Manager
    """

    def __init__(self, question_file):

        self.question_file = Path(question_file)

        self.questions = []

        self.load_questions()

    # =====================================================
    # Load Questions
    # =====================================================

    def load_questions(self):

        try:

            if not self.question_file.exists():

                self.question_file.parent.mkdir(

                    parents=True,

                    exist_ok=True

                )

                with open(

                    self.question_file,

                    "w",

                    encoding="utf-8"

                ) as file:

                    json.dump([], file, indent=4)

            with open(

                self.question_file,

                "r",

                encoding="utf-8"

            ) as file:

                self.questions = json.load(file)

            Logger.success("Questions Loaded")

        except Exception as error:

            Logger.error(str(error))

            self.questions = []

    # =====================================================
    # Save Questions
    # =====================================================

    def save_questions(self):

        with open(

            self.question_file,

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                self.questions,

                file,

                indent=4,

                ensure_ascii=False

            )

    # =====================================================
    # Total Questions
    # =====================================================

    def total_questions(self):

        return len(self.questions)

    # =====================================================
    # Shuffle Questions
    # =====================================================

    def shuffle_questions(self):

        random.shuffle(self.questions)

    # =====================================================
    # Random Questions
    # =====================================================

    def get_random_questions(

        self,

        number=10

    ):

        if len(self.questions) <= number:

            return self.questions

        return random.sample(

            self.questions,

            number

        )

    # =====================================================
    # Search Question
    # =====================================================

    def search_question(

        self,

        keyword

    ):

        result = []

        for question in self.questions:

            if keyword.lower() in question["question"].lower():

                result.append(question)

        return result

    # =====================================================
    # Add Question
    # =====================================================

    def add_question(

        self,

        question,

        options,

        answer,

        category="General",

        difficulty="Easy"

    ):

        self.questions.append({

            "question": question,

            "options": options,

            "answer": answer,

            "category": category,

            "difficulty": difficulty

        })

        self.save_questions()

        Logger.success("Question Added")

    # =====================================================
    # Delete Question
    # =====================================================

    def delete_question(

        self,

        question_text

    ):

        before = len(self.questions)

        self.questions = [

            q

            for q in self.questions

            if q["question"] != question_text

        ]

        self.save_questions()

        return before != len(self.questions)

    # =====================================================
    # Questions By Category
    # =====================================================

    def category_questions(

        self,

        category

    ):

        return [

            q

            for q in self.questions

            if q.get(

                "category",

                ""

            ).lower() == category.lower()

        ]

    # =====================================================
    # Questions By Difficulty
    # =====================================================

    def difficulty_questions(

        self,

        difficulty

    ):

        return [

            q

            for q in self.questions

            if q.get(

                "difficulty",

                ""

            ).lower() == difficulty.lower()

        ]

    # =====================================================
    # Validate Questions
    # =====================================================

    def validate(self):

        valid = []

        for question in self.questions:

            if (

                "question" in question

                and

                "options" in question

                and

                "answer" in question

            ):

                valid.append(question)

        return valid

    # =====================================================
    # Display Summary
    # =====================================================

    def summary(self):

        print()

        print("=" * 60)

        print("QUESTION DATABASE")

        print("=" * 60)

        print(

            f"Total Questions : {self.total_questions()}"

        )

        print("=" * 60)

    # =====================================================
    # Display Questions
    # =====================================================

    def display_questions(self):

        if not self.questions:

            print("\nNo Questions Available.")

            return

        print()

        print("=" * 80)

        print("QUESTION LIST")

        print("=" * 80)

        for number, question in enumerate(

            self.questions,

            start=1

        ):

            print()

            print(f"{number}. {question['question']}")

            for option in question["options"]:

                print(option)

            print(f"Answer : {question['answer']}")

            print("-" * 80)