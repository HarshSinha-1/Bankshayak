"""Run the money-movement test suite against the real database with rollback."""

import unittest

from django.core.management.base import BaseCommand
from django.test.utils import setup_test_environment, teardown_test_environment

from banking import operation_tests


class Command(BaseCommand):
    help = "Verify deposit, withdrawal, transfer and idempotency behaviour."

    def handle(self, *args, **options):
        setup_test_environment()
        try:
            suite = unittest.defaultTestLoader.loadTestsFromModule(operation_tests)
            runner = unittest.TextTestRunner(stream=self.stdout, verbosity=2)
            result = runner.run(suite)
        finally:
            teardown_test_environment()
        if not result.wasSuccessful():
            self.stderr.write("Money-movement verification failed.")
            raise SystemExit(1)
        self.stdout.write(self.style.SUCCESS("All money-movement checks passed."))
