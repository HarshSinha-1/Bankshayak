"""Create (or promote) the staff user allowed to perform deposits."""

import os
import secrets
import string

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

User = get_user_model()


def generate_password():
    alphabet = string.ascii_letters + string.digits + "!@#$%_-"
    while True:
        password = "".join(secrets.choice(alphabet) for _ in range(20))
        if (
            any(c.islower() for c in password)
            and any(c.isupper() for c in password)
            and any(c.isdigit() for c in password)
            and any(c in "!@#$%_-" for c in password)
        ):
            return password


class Command(BaseCommand):
    help = "Create the admin user permitted to make deposits."

    def add_arguments(self, parser):
        parser.add_argument(
            "--username",
            default=os.getenv("DEPOSIT_ADMIN_USERNAME", "BANK_ADMIN"),
            help="Admin username (defaults to DEPOSIT_ADMIN_USERNAME or BANK_ADMIN).",
        )

    def handle(self, *args, **options):
        username = options["username"]
        if not username:
            raise CommandError("A non-empty admin username is required.")

        with transaction.atomic():
            user = User.objects.filter(username=username).first()
            if user is None:
                password = os.getenv("DEPOSIT_ADMIN_PASSWORD") or generate_password()
                user = User.objects.create_user(
                    username=username,
                    password=password,
                    is_staff=True,
                )
                self.stdout.write(self.style.SUCCESS(f"Created admin user: {username}"))
                self.stdout.write(
                    self.style.WARNING(
                        f"ADMIN PASSWORD (shown once): {password}"
                    )
                )
            elif not user.is_staff:
                user.is_staff = True
                user.save(update_fields=["is_staff"])
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Promoted existing user '{username}' to staff."
                    )
                )
            else:
                self.stdout.write(
                    f"Admin user '{username}' already exists and is staff."
                )
