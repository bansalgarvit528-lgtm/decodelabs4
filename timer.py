"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Timer Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

import time


class Timer:
    """
    Professional Timer Manager
    """

    def __init__(self, seconds=30):

        self.limit = seconds

        self.start_time = None

        self.end_time = None

    # =====================================================
    # Start Timer
    # =====================================================

    def start(self):

        self.start_time = time.time()

        self.end_time = None

    # =====================================================
    # Stop Timer
    # =====================================================

    def stop(self):

        if self.start_time is not None:

            self.end_time = time.time()

    # =====================================================
    # Time Taken
    # =====================================================

    def time_taken(self):

        if self.start_time is None:

            return 0

        end = self.end_time if self.end_time else time.time()

        return round(end - self.start_time, 2)

    # =====================================================
    # Remaining Time
    # =====================================================

    def remaining_time(self):

        remaining = self.limit - self.time_taken()

        if remaining < 0:

            remaining = 0

        return round(remaining, 2)

    # =====================================================
    # Check Timeout
    # =====================================================

    def is_timeout(self):

        return self.time_taken() >= self.limit

    # =====================================================
    # Reset Timer
    # =====================================================

    def reset(self):

        self.start_time = None

        self.end_time = None

    # =====================================================
    # Display Timer
    # =====================================================

    def display(self):

        print(f"Time Remaining : {self.remaining_time()} sec")

    # =====================================================
    # Timer Summary
    # =====================================================

    def summary(self):

        print()

        print("=" * 50)

        print("TIMER SUMMARY")

        print("=" * 50)

        print(f"Limit          : {self.limit} sec")

        print(f"Time Taken     : {self.time_taken()} sec")

        print(f"Remaining Time : {self.remaining_time()} sec")

        print("=" * 50)