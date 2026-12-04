from rest_framework import serializers

from banking.service_requests.models import ServiceRequests
from banking.service_requests.services import (
    get_service_requests as get_customer_service_requests,
)


GET_SERVICE_REQUESTS_DEFINITION = {
    "type": "function",
    "function": {
        "name": "get_service_requests",
        "description": (
            "Retrieve the authenticated customer's "
            "service requests, including ticket number, "
            "category, priority and status."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False,
        },
    },
}


class GetServiceRequestsArguments(serializers.Serializer):
    pass


class AIServiceRequestSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceRequests
        fields = (
            "ticket_number",
            "category",
            "description",
            "priority",
            "status",
            "created_at",
            "updated_at",
        )


def get_service_requests(customer):
    """
    Retrieve customer-scoped service request information.
    """

    service_requests = get_customer_service_requests(customer)

    return {
        "service_requests": AIServiceRequestSerializer(
            service_requests,
            many=True,
        ).data,
    }
