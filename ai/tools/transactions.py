from rest_framework import serializers

from banking.transactions.models import Transactions


GET_TRANSACTIONS_DEFINITION = {
    "type": "function",
    "function": {
        "name": "get_transactions",
        "description": (
            "Retrieve the authenticated customer's "
            "recent transactions. Supports date and "
            "transaction type filters."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "start_date": {
                    "type": "string",
                    "description": "Start date in YYYY-MM-DD format.",
                },
                "end_date": {
                    "type": "string",
                    "description": "End date in YYYY-MM-DD format.",
                },
                "transaction_type": {
                    "type": "string",
                    "description": "Optional transaction type.",
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum records, between 1 and 20.",
                },
            },
            "required": [],
            "additionalProperties": False,
        },
    },
}


class GetTransactionsArguments(serializers.Serializer):
    start_date = serializers.DateField(required=False)
    end_date = serializers.DateField(required=False)

    transaction_type = serializers.CharField(
        required=False,
        max_length=30,
    )

    limit = serializers.IntegerField(
        required=False,
        min_value=1,
        max_value=20,
        default=10,
    )

    def validate(self, attrs):
        start = attrs.get("start_date")
        end = attrs.get("end_date")

        if start and end and start > end:
            raise serializers.ValidationError(
                "Start date cannot be after end date."
            )

        return attrs


class AITransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transactions
        fields = (
            "reference_number",
            "transaction_type",
            "amount",
            "transaction_status",
            "occurred_at",
        )


def get_transactions(customer, **filters):
    from banking.transactions.services import (
        get_customer_transactions,
    )

    queryset = get_customer_transactions(customer)

    if filters.get("start_date"):
        queryset = queryset.filter(
            occurred_at__date__gte=filters["start_date"]
        )

    if filters.get("end_date"):
        queryset = queryset.filter(
            occurred_at__date__lte=filters["end_date"]
        )

    if filters.get("transaction_type"):
        queryset = queryset.filter(
            transaction_type__iexact=filters["transaction_type"]
        )

    limit = filters.get("limit", 10)

    transactions = queryset.order_by("-occurred_at")[:limit]

    return {
        "transactions": AITransactionSerializer(
            transactions,
            many=True,
        ).data,
    }



GET_TRANSACTION_DETAILS_DEFINITION = {
    "type": "function",
    "function": {
        "name": "get_transaction_details",
        "description": (
            "Retrieve details of a specific transaction "
            "belonging to the authenticated customer."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "reference_number": {
                    "type": "string",
                    "description": "Transaction reference number.",
                }
            },
            "required": ["reference_number"],
            "additionalProperties": False,
        },
    },
}


class GetTransactionDetailsArguments(serializers.Serializer):
    reference_number = serializers.CharField(
        max_length=100
    )


def get_transaction_details(customer, reference_number):
    from banking.transactions.services import (
        get_customer_transactions,
    )

    transaction = get_customer_transactions(
        customer
    ).filter(
        reference_number=reference_number
    ).first()

    if transaction is None:
        return {
            "found": False,
            "message": "Transaction not found.",
        }

    return {
        "found": True,
        "transaction": AITransactionSerializer(
            transaction
        ).data,
    }