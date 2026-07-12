"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Utility Functions
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

import os
import time

from config import (
    PROJECT_NAME,
    PROJECT_VERSION,
    AUTHOR
)


class UI:
    """
    Professional Console UI
    """

    @staticmethod
    def clear():

        os.system("cls" if os.name == "nt" else "clear")

    # =====================================================
    # Title
    # =====================================================

    @staticmethod
    def title():

        UI.clear()

        print()

        print("=" * 70)

        print(f"{PROJECT_NAME:^70}")

        print(f"{PROJECT_VERSION:^70}")

        print()

        print(f"Developed By : {AUTHOR:^52}")

        print("=" * 70)

    # =====================================================
    # Heading
    # =====================================================

    @staticmethod
    def heading(text):

        print()

        print("=" * 70)

        print(f"{text:^70}")

        print("=" * 70)

    # =====================================================
    # Success
    # =====================================================

    @staticmethod
    def success(message):

        print()

        print(f"✅ {message}")

    # =====================================================
    # Error
    # =====================================================

    @staticmethod
    def error(message):

        print()

        print(f"❌ {message}")

    # =====================================================
    # Warning
    # =====================================================

    @staticmethod
    def warning(message):

        print()

        print(f"⚠️ {message}")

    # =====================================================
    # Information
    # =====================================================

    @staticmethod
    def info(message):

        print()

        print(f"ℹ️ {message}")

    # =====================================================
    # Divider
    # =====================================================

    @staticmethod
    def line():

        print("-" * 70)

    # =====================================================
    # Pause
    # =====================================================

    @staticmethod
    def pause():

        input("\nPress Enter to Continue...")

    # =====================================================
    # Loading Animation
    # =====================================================

    @staticmethod
    def loading(message="Loading", seconds=2):

        print()

        print(message, end="", flush=True)

        for _ in range(seconds * 3):

            print(".", end="", flush=True)

            time.sleep(0.3)

        print()

    # =====================================================
    # Progress Bar
    # =====================================================

    @staticmethod
    def progress(current, total):

        bar = "█" * current

        space = "░" * (total - current)

        print()

        print(f"[{bar}{space}] {current}/{total}")

    # =====================================================
    # Menu
    # =====================================================

    @staticmethod
    def menu(title, options):

        UI.heading(title)

        for number, option in enumerate(options, start=1):

            print(f"{number}. {option}")

        print("0. Exit")

        UI.line()