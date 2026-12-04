from rest_framework import serializers

from banking.loans.models import Loans
from banking.loans.services import get_loans as get_customer_loans


GET_LOANS_DEFINITION = {
    "type": "function",
    "function": {
        "name": "get_loans",
        "description": (
            "Retrieve the authenticated customer's "
            "loans, including loan type, amounts, "
            "interest rate, tenure and status."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False,
        },
    },
}


class GetLoansArguments(serializers.Serializer):
    pass


class AILoanSerializer(serializers.ModelSerializer):

    class Meta:
        model = Loans
        fields = (
            "loan_type",
            "principal_amount",
            "annual_interest_rate",
            "tenure_months",
            "outstanding_amount",
            "loan_status",
            "created_at",
        )


def get_loans(customer):
    """
    Retrieve customer-scoped loan information.
    """

    loans = get_customer_loans(customer)

    return {
        "loans": AILoanSerializer(
            loans,
            many=True,
        ).data,
    }
