"""Reusable wrapper that makes money-movement endpoints idempotent."""

import json

from django.contrib.auth import get_user_model
from django.db import transaction
from rest_framework import status
from rest_framework.response import Response

from .models import IdempotencyRecord

User = get_user_model()


def _json_safe(value):
    """Convert DRF response data into plain JSON-serialisable values."""
    return json.loads(json.dumps(value, default=str))


def run_idempotent(request, operation, handler):
    """Run ``handler`` once per (user, Idempotency-Key) pair.

    Repeating a request with the same key and operation replays the stored
    response instead of performing the money movement again.
    """
    key = (request.headers.get("Idempotency-Key") or "").strip()
    if not key:
        return Response(
            {"detail": "Idempotency-Key header is required."},
            status=status.HTTP_400_BAD_REQUEST,
        )
    if len(key) > 255:
        return Response(
            {"detail": "Idempotency-Key header is too long."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    with transaction.atomic():
        # Serialise concurrent requests that carry the same key for this user.
        User.objects.select_for_update().get(pk=request.user.pk)

        record, created = IdempotencyRecord.objects.get_or_create(
            user=request.user,
            key=key,
            defaults={"operation": operation},
        )
        if not created:
            if record.operation != operation:
                return Response(
                    {
                        "detail": (
                            "Idempotency-Key was already used for a "
                            "different operation."
                        )
                    },
                    status=status.HTTP_409_CONFLICT,
                )
            return Response(
                record.response_data,
                status=record.response_status or status.HTTP_200_OK,
            )

        response = handler()
        record.response_status = response.status_code
        record.response_data = _json_safe(response.data)
        record.save(update_fields=["response_status", "response_data"])
        return response
