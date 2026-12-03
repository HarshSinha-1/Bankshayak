
import secrets
import string

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from banking.models import Customers, CustomerProfile


User = get_user_model()


def generate_temporary_password():
    """Generate a unique, reasonably strong demo password."""
    alphabet = string.ascii_letters + string.digits + "!@#$%_-"
    while True:
        password = "".join(
            secrets.choice(alphabet) for _ in range(20)
        )
        if (
            any(c.islower() for c in password)
            and any(c.isupper() for c in password)
            and any(c.isdigit() for c in password)
            and any(c in "!@#$%_-" for c in password)
        ):
            return password


class Command(BaseCommand):
    help = "Create demo login accounts for existing banking customers."

    def handle(self, *args, **options):
        created_count = 0
        skipped_count = 0
        credentials = []

        customers = Customers.objects.all().order_by("customer_code")

        if not customers.exists():
            raise CommandError(
                "No customers found. Check the database connection."
            )

        with transaction.atomic():
            for customer in customers:
                existing_profile = CustomerProfile.objects.filter(
                    customer=customer
                ).first()

                if existing_profile:
                    skipped_count += 1
                    self.stdout.write(
                        f"SKIPPED: {customer.customer_code} "
                        "(login already linked)"
                    )
                    continue

                username = customer.customer_code

                if User.objects.filter(username=username).exists():
                    raise CommandError(
                        f"Username '{username}' already exists but is not "
                        "linked to this customer. Resolve this conflict "
                        "before running the command again."
                    )

                password = generate_temporary_password()

                user = User.objects.create_user(
                    username=username,
                    password=password,
                )

                CustomerProfile.objects.create(
                    user=user,
                    customer=customer,
                )

                credentials.append((username, password))
                created_count += 1

        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS(
            f"Created {created_count} login(s). "
            f"Skipped {skipped_count} existing link(s)."
        ))

        if credentials:
            self.stdout.write("")
            self.stdout.write(
                self.style.WARNING(
                    "DEMO CREDENTIALS — save these securely now."
                )
            )
            for username, password in credentials:
                self.stdout.write(f"Username: {username} | Password: {password}")

            self.stdout.write("")
            self.stdout.write(
                "Passwords are shown only for newly created logins. "
                "They cannot be recovered from Django's password hashes."
            )
