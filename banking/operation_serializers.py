"""Request, result and filter serializers for money-movement endpoints."""

from decimal import Decimal

from rest_framework import serializers

from .transactions.models import Transactions


class AmountRequestSerializer(serializers.Serializer):
    amount = serializers.DecimalField(
        max_digits=14,
        decimal_places=2,
        min_value=Decimal("0.01"),
        rounding=None,
    )
    description = serializers.CharField(
        max_length=250,
        required=False,
        allow_blank=True,
        allow_null=True,
    )


class DepositRequestSerializer(AmountRequestSerializer):
    pass


class WithdrawalRequestSerializer(AmountRequestSerializer):
    pass


class TransferRequestSerializer(AmountRequestSerializer):
    destination_account_number = serializers.CharField(
        max_length=24,
        min_length=1,
        trim_whitespace=True,
    )


class TransactionResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transactions
        fields = [
            "reference_number",
            "transaction_type",
            "amount",
            "description",
            "transaction_status",
            "occurred_at",
        ]


class OperationResultSerializer(serializers.Serializer):
    message = serializers.CharField()
    account_number = serializers.CharField()
    balance = serializers.DecimalField(max_digits=14, decimal_places=2)
    transactions = TransactionResultSerializer(many=True)
    destination_account_number = serializers.CharField(required=False)
    destination_balance = serializers.DecimalField(
        max_digits=14,
        decimal_places=2,
        required=False,
    )


class TransactionFilterSerializer(serializers.Serializer):
    transaction_type = serializers.CharField(max_length=20, required=False)
    transaction_status = serializers.CharField(max_length=20, required=False)
    account_number = serializers.CharField(max_length=24, required=False)
    date_from = serializers.DateTimeField(required=False)
    date_to = serializers.DateTimeField(required=False)
    min_amount = serializers.DecimalField(
        max_digits=14,
        decimal_places=2,
        required=False,
    )
    max_amount = serializers.DecimalField(
        max_digits=14,
        decimal_places=2,
        required=False,
    )


class TransactionDetailSerializer(serializers.ModelSerializer):
    account_number = serializers.CharField(
        source="account.account_number",
        read_only=True,
    )
    customer_name = serializers.CharField(
        source="account.customer.full_name",
        read_only=True,
    )

    class Meta:
        model = Transactions
        fields = [
            "reference_number",
            "account_number",
            "customer_name",
            "transaction_type",
            "amount",
            "description",
            "transaction_status",
            "occurred_at",
        ]
