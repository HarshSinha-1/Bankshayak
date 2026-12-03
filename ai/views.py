from rest_framework import status
from rest_framework.decorators import (
    api_view,
    permission_classes,
    throttle_classes,
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from drf_spectacular.utils import extend_schema

from banking.common import get_linked_customer

from .serializers import (
    ChatRequestSerializer,
    ChatResponseSerializer,
)
from .orchestrator import run_chat
from .exceptions import AIServiceError
from .throttles import AIChatThrottle


@extend_schema(
    tags=["AI"],
    request=ChatRequestSerializer,
    responses={
        200: ChatResponseSerializer,
        400: None,
        401: None,
        403: None,
        429: None,
        503: None,
    },
    summary="Chat with Bank Sahayak",
)
@api_view(["POST"])
@permission_classes([IsAuthenticated])
@throttle_classes([AIChatThrottle])
def chat(request):

    serializer = ChatRequestSerializer(
        data=request.data
    )
    serializer.is_valid(raise_exception=True)

    customer = get_linked_customer(request)

    if customer is None:
        return Response(
            {"detail": "No linked customer account."},
            status=status.HTTP_403_FORBIDDEN,
        )

    try:
        result = run_chat(
            user_message=serializer.validated_data["message"],
            customer=customer,
        )

    except AIServiceError:
        return Response(
            {
                "detail": "AI service is temporarily unavailable."
            },
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    return Response(
        ChatResponseSerializer(result).data,
        status=status.HTTP_200_OK,
    )