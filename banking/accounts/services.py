"""Read-only retrieval services for the accounts feature."""

from .models import Accounts


def get_customer_accounts(customer):
    """Return the customer's accounts, ordered by account number."""
    return Accounts.objects.filter(
        customer=customer
    ).select_related("customer").order_by("account_number")


def get_account_by_number(account_number, customer=None):
    """
    Return the account with ``account_number`` or None.

    When ``customer`` is given, the lookup is restricted to that
    customer's accounts.
    """
    queryset = Accounts.objects.select_related("customer")
    if customer is not None:
        queryset = queryset.filter(customer=customer)
    return queryset.filter(account_number=account_number).first()
