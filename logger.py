"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Logger
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

from datetime import datetime
from pathlib import Path

from config import LOG_DIR


class Logger:
    """
    Professional Logger
    """

    LOG_FILE = LOG_DIR / "application.log"

    @staticmethod
    def write(level, message):
        """
        Write log into file
        """

        time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        log = f"[{time}] [{level}] {message}\n"

        with open(

            Logger.LOG_FILE,

            "a",

            encoding="utf-8"

        ) as file:

            file.write(log)

    # ==========================================
    # Information
    # ==========================================

    @staticmethod
    def info(message):

        Logger.write(

            "INFO",

            message

        )

    # ==========================================
    # Warning
    # ==========================================

    @staticmethod
    def warning(message):

        Logger.write(

            "WARNING",

            message

        )

    # ==========================================
    # Error
    # ==========================================

    @staticmethod
    def error(message):

        Logger.write(

            "ERROR",

            message

        )

    # ==========================================
    # Success
    # ==========================================

    @staticmethod
    def success(message):

        Logger.write(

            "SUCCESS",

            message

        )

    # ==========================================
    # Debug
    # ==========================================

    @staticmethod
    def debug(message):

        Logger.write(

            "DEBUG",

            message

        )

    # ==========================================
    # Separator
    # ==========================================

    @staticmethod
    def line():

        with open(

            Logger.LOG_FILE,

            "a",

            encoding="utf-8"

        ) as file:

            file.write(

                "-" * 70 + "\n"

            )

    # ==========================================
    # Clear Log
    # ==========================================

    @staticmethod
    def clear():

        with open(

            Logger.LOG_FILE,

            "w",

            encoding="utf-8"

        ) as file:

            file.write("")

    # ==========================================
    # Read Log
    # ==========================================

    @staticmethod
    def read():

        if Logger.LOG_FILE.exists():

            with open(

                Logger.LOG_FILE,

                "r",

                encoding="utf-8"

            ) as file:

                return file.read()

        return ""

    # ==========================================
    # Display Log
    # ==========================================

    @staticmethod
    def display():

        print()

        print("=" * 70)

        print("APPLICATION LOG")

        print("=" * 70)

        print(

            Logger.read()

        )

        print("=" * 70)