"""
=========================================================
General Knowledge Quiz Pro V9
Enterprise Backup Manager
=========================================================

Author  : Garvit Bansal
Version : 9.0 Enterprise Edition
=========================================================
"""

import shutil
from pathlib import Path
from datetime import datetime

from logger import Logger


class BackupManager:
    """
    Professional Backup Manager
    """

    def __init__(self):

        self.data_folder = Path("data")

        self.backup_folder = Path("backups")

        self.backup_folder.mkdir(

            parents=True,

            exist_ok=True

        )

    # =====================================================
    # Create Backup
    # =====================================================

    def create_backup(self):

        timestamp = datetime.now().strftime(

            "%Y%m%d_%H%M%S"

        )

        destination = self.backup_folder / timestamp

        destination.mkdir()

        count = 0

        for file in self.data_folder.glob("*.json"):

            shutil.copy(

                file,

                destination / file.name

            )

            count += 1

        Logger.success(

            f"{count} Files Backed Up"

        )

        return destination

    # =====================================================
    # List Backups
    # =====================================================

    def list_backups(self):

        backups = sorted(

            self.backup_folder.iterdir(),

            reverse=True

        )

        return backups

    # =====================================================
    # Display Backups
    # =====================================================

    def display_backups(self):

        backups = self.list_backups()

        print()

        print("=" * 60)

        print("AVAILABLE BACKUPS")

        print("=" * 60)

        if not backups:

            print("No Backups Found.")

        else:

            for index, backup in enumerate(

                backups,

                start=1

            ):

                print(

                    f"{index}. {backup.name}"

                )

        print("=" * 60)

    # =====================================================
    # Restore Backup
    # =====================================================

    def restore_backup(

        self,

        backup_name

    ):

        source = self.backup_folder / backup_name

        if not source.exists():

            Logger.error(

                "Backup Not Found"

            )

            return False

        for file in source.glob("*.json"):

            shutil.copy(

                file,

                self.data_folder / file.name

            )

        Logger.success(

            "Backup Restored"

        )

        return True

    # =====================================================
    # Delete Backup
    # =====================================================

    def delete_backup(

        self,

        backup_name

    ):

        folder = self.backup_folder / backup_name

        if folder.exists():

            shutil.rmtree(folder)

            Logger.warning(

                "Backup Deleted"

            )

            return True

        return False

    # =====================================================
    # Delete All Backups
    # =====================================================

    def clear_backups(self):

        for folder in self.backup_folder.iterdir():

            if folder.is_dir():

                shutil.rmtree(folder)

        Logger.warning(

            "All Backups Removed"

        )

    # =====================================================
    # Backup Information
    # =====================================================

    def info(self):

        print()

        print("=" * 60)

        print("BACKUP LOCATION")

        print("=" * 60)

        print(self.backup_folder)

        print("=" * 60)