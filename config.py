"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Configuration File
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

from pathlib import Path

# =====================================================
# Project Information
# =====================================================

PROJECT_NAME = "General Knowledge Quiz Pro"

PROJECT_VERSION = "9.0 Enterprise Edition"

AUTHOR = "Garvit Bansal"

# =====================================================
# Base Directory
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

# =====================================================
# Project Folders
# =====================================================

DATA_DIR = BASE_DIR / "data"

QUESTION_DIR = BASE_DIR / "questions"
# Question File
QUESTION_FILE = QUESTION_DIR / "general.json"

REPORT_DIR = BASE_DIR / "reports"

CHART_DIR = BASE_DIR / "charts"

EXPORT_DIR = BASE_DIR / "exports"

BACKUP_DIR = BASE_DIR / "backup"

LOG_DIR = BASE_DIR / "logs"

# =====================================================
# Database Files
# =====================================================

USERS_FILE = DATA_DIR / "users.json"

LEADERBOARD_FILE = DATA_DIR / "leaderboard.json"

HISTORY_FILE = DATA_DIR / "history.json"

SETTINGS_FILE = DATA_DIR / "settings.json"

# =====================================================
# Question Files
# =====================================================

EASY_FILE = QUESTION_DIR / "easy.json"

MEDIUM_FILE = QUESTION_DIR / "medium.json"

HARD_FILE = QUESTION_DIR / "hard.json"

# =====================================================
# Quiz Configuration
# =====================================================

QUESTIONS_PER_QUIZ = 10

QUIZ_TIMER = 30

PASS_PERCENTAGE = 40

# =====================================================
# XP Configuration
# =====================================================

XP_PER_CORRECT = 10

XP_QUIZ_COMPLETION = 20

XP_PERFECT_SCORE = 50

LEVEL_XP = 500

# =====================================================
# Grades
# =====================================================

GRADE_RULES = {

    90: "A+",

    80: "A",

    70: "B+",

    60: "B",

    50: "C",

    40: "D"

}

# =====================================================
# Achievement Badges
# =====================================================

BADGES = {

    100: "🏆 Legend",

    90: "🥇 Gold",

    75: "🥈 Silver",

    60: "🥉 Bronze",

    40: "🎯 Beginner"

}

# =====================================================
# Create Folders Automatically
# =====================================================

FOLDERS = [

    DATA_DIR,

    QUESTION_DIR,

    REPORT_DIR,

    CHART_DIR,

    EXPORT_DIR,

    BACKUP_DIR,

    LOG_DIR

]

for folder in FOLDERS:

    folder.mkdir(

        parents=True,

        exist_ok=True

    )