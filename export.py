"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Export Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

import json
import csv
from pathlib import Path

from logger import Logger


class ExportManager:
    """
    Professional Export Manager
    """

    def __init__(self):

        self.export_folder = Path("exports")

        self.export_folder.mkdir(

            parents=True,

            exist_ok=True

        )

    # =====================================================
    # Export JSON
    # =====================================================

    def export_json(

        self,

        filename,

        data

    ):

        file = self.export_folder / filename

        if file.suffix == "":

            file = file.with_suffix(".json")

        with open(

            file,

            "w",

            encoding="utf-8"

        ) as f:

            json.dump(

                data,

                f,

                indent=4,

                ensure_ascii=False

            )

        Logger.success(

            f"JSON Exported : {file.name}"

        )

    # =====================================================
    # Export CSV
    # =====================================================

    def export_csv(

        self,

        filename,

        data

    ):

        if not data:

            return

        file = self.export_folder / filename

        if file.suffix == "":

            file = file.with_suffix(".csv")

        with open(

            file,

            "w",

            newline="",

            encoding="utf-8"

        ) as f:

            writer = csv.DictWriter(

                f,

                fieldnames=data[0].keys()

            )

            writer.writeheader()

            writer.writerows(data)

        Logger.success(

            f"CSV Exported : {file.name}"

        )

    # =====================================================
    # Export TXT
    # =====================================================

    def export_txt(

        self,

        filename,

        data

    ):

        file = self.export_folder / filename

        if file.suffix == "":

            file = file.with_suffix(".txt")

        with open(

            file,

            "w",

            encoding="utf-8"

        ) as f:

            if isinstance(data, dict):

                for key, value in data.items():

                    f.write(

                        f"{key} : {value}\n"

                    )

            elif isinstance(data, list):

                for item in data:

                    f.write(

                        str(item) + "\n"

                    )

            else:

                f.write(

                    str(data)

                )

        Logger.success(

            f"TXT Exported : {file.name}"

        )

    # =====================================================
    # Export All
    # =====================================================

    def export_all(

        self,

        filename,

        data

    ):

        self.export_json(

            filename,

            data

        )

        self.export_txt(

            filename,

            data

        )

        if isinstance(data, list):

            self.export_csv(

                filename,

                data

            )

    # =====================================================
    # Export Folder
    # =====================================================

    def folder(self):

        return self.export_folder