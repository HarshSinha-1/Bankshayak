import uuid

from django.utils import timezone
from rest_framework import serializers

from .models import Loans


class LoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Loans
        fields = [
            "loan_type",
            "principal_amount",
            "annual_interest_rate",
            "tenure_months",
            "outstanding_amount",
            "loan_status",
            "created_at",
        ]


class LoanCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating a loan request (status defaults to PENDING)."""

    outstanding_amount = serializers.DecimalField(
        max_digits=14, decimal_places=2, required=False
    )

    class Meta:
        model = Loans
        fields = [
            "loan_type",
            "principal_amount",
            "annual_interest_rate",
            "tenure_months",
            "outstanding_amount",
        ]

    def create(self, validated_data):
        if validated_data.get("outstanding_amount") is None:
            validated_data["outstanding_amount"] = validated_data["principal_amount"]
        validated_data["loan_status"] = "PENDING"
        validated_data["created_at"] = timezone.now()
        return Loans.objects.create(loan_id=uuid.uuid4(), **validated_data)
