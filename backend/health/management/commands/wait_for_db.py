"""
Custom database checkpoint to ensure conectivity and proper configuration
usage: python manage.py wait_for_db
"""

import time

from django.core.management.base import BaseCommand, CommandError
from django.db import connections
from django.db.utils import OperationalError


class Command(BaseCommand):
    help = "waits until the database is available"

    def handle(self, *args, **options):
        max_attempts = 30
        for attempt in range(max_attempts):
            try:
                connections["default"].ensure_connection()
                self.stdout.write("DB up and running")
                return
            except OperationalError as exc:
                if attempt == max_attempts:
                    raise CommandError(
                        f"Database unavailable after {max_attempts} attempts"
                    ) from exc
                self.stdout.write(
                    f"Database unavailable : (attempt {attempt}/{max_attempts}), retrying..."
                )
                time.sleep(1)
