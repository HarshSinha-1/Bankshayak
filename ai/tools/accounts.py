from rest_framework import serializers

from banking.accounts.models import Accounts
from banking.accounts.services import get_customer_accounts


GET_ACCOUNTS_DEFINITION = {
    "type": "function",
    "function": {
        "name": "get_accounts",
        "description": (
            "Retrieve the authenticated customer's "
            "bank accounts and current balances."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False,
        },
    },
}


class GetAccountsArguments(serializers.Serializer):
    pass


class AIAccountSerializer(serializers.ModelSerializer):

    account_number = serializers.SerializerMethodField()

    class Meta:
        model = Accounts
        fields = (
            "account_number",
            "account_type",
            "balance",
        )

    def get_account_number(self, obj):
        number = str(obj.account_number)
        return "XXXX" + number[-4:]


def get_accounts(customer):
    """
    Retrieve customer-scoped account information.
    """

    accounts = get_customer_accounts(customer)

    return {
        "accounts": AIAccountSerializer(
            accounts,
            many=True,
        ).data,
    }