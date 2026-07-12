"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Database Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

import json
from pathlib import Path

from logger import Logger


class Database:
    """
    Professional JSON Database Manager
    """

    def __init__(self, file_path):

        self.file_path = Path(file_path)

        self.create_database()

    # =====================================================
    # Create Database
    # =====================================================

    def create_database(self):

        self.file_path.parent.mkdir(

            parents=True,

            exist_ok=True

        )

        if not self.file_path.exists():

            with open(

                self.file_path,

                "w",

                encoding="utf-8"

            ) as file:

                json.dump(

                    [],

                    file,

                    indent=4

                )

            Logger.info(

                f"Database Created : {self.file_path.name}"

            )

    # =====================================================
    # Load Data
    # =====================================================

    def load_data(self):

        try:

            with open(

                self.file_path,

                "r",

                encoding="utf-8"

            ) as file:

                return json.load(file)

        except json.JSONDecodeError:

            Logger.error(

                f"Invalid JSON : {self.file_path.name}"

            )

            return []

        except Exception as error:

            Logger.error(

                str(error)

            )

            return []

    # =====================================================
    # Save Data
    # =====================================================

    def save_data(self, data):

        try:

            with open(

                self.file_path,

                "w",

                encoding="utf-8"

            ) as file:

                json.dump(

                    data,

                    file,

                    indent=4,

                    ensure_ascii=False

                )

            Logger.success(

                f"Saved : {self.file_path.name}"

            )

        except Exception as error:

            Logger.error(

                str(error)

            )

    # =====================================================
    # Get All Records
    # =====================================================

    def get_all(self):

        return self.load_data()

    # =====================================================
    # Count Records
    # =====================================================

    def count(self):

        return len(

            self.load_data()

        )

    # =====================================================
    # Add Record
    # =====================================================

    def add(self, record):

        data = self.load_data()

        data.append(record)

        self.save_data(data)

        Logger.info("Record Added")

    # =====================================================
    # Search Record
    # =====================================================

    def search(self, key, value):

        data = self.load_data()

        for record in data:

            if record.get(key) == value:

                return record

        return None

    # =====================================================
    # Record Exists
    # =====================================================

    def exists(self, key, value):

        return self.search(

            key,

            value

        ) is not None

    # =====================================================
    # Update Record
    # =====================================================

    def update(self, key, value, new_record):

        data = self.load_data()

        updated = False

        for index, record in enumerate(data):

            if record.get(key) == value:

                data[index] = new_record

                updated = True

                break

        if updated:

            self.save_data(data)

            Logger.success(

                "Record Updated"

            )

        return updated

    # =====================================================
    # Delete Record
    # =====================================================

    def delete(self, key, value):

        data = self.load_data()

        new_data = []

        deleted = False

        for record in data:

            if record.get(key) == value:

                deleted = True

                continue

            new_data.append(record)

        if deleted:

            self.save_data(new_data)

            Logger.warning(

                "Record Deleted"

            )

        return deleted

    # =====================================================
    # Clear Database
    # =====================================================

    def clear(self):

        self.save_data([])

        Logger.warning(

            "Database Cleared"

        )

    # =====================================================
    # Display Records
    # =====================================================

    def display(self):

        data = self.load_data()

        print()

        print("=" * 70)

        print("DATABASE RECORDS")

        print("=" * 70)

        if not data:

            print("No Records Found.")

        else:

            for number, record in enumerate(

                data,

                start=1

            ):

                print(

                    f"{number}. {record}"

                )

        print("=" * 70)