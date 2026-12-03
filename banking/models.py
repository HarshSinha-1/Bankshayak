from django.conf import settings
from django.db import models


class Customers(models.Model):
    customer_id = models.UUIDField(primary_key=True)
    customer_code = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=100)
    email = models.CharField(max_length=150, unique=True, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    city = models.CharField(max_length=80, blank=True, null=True)
    customer_status = models.CharField(max_length=20)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "customers"

    def __str__(self):
        return self.full_name


class CustomerProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="customer_profile",
    )
    customer = models.OneToOneField(
        Customers,
        on_delete=models.PROTECT,
        related_name="login_profile",
    )

    class Meta:
        db_table = "banking_customerprofile"

    def __str__(self):
        return f"{self.user.username} - {self.customer.customer_code}"


class IdempotencyRecord(models.Model):
    """Stores the first result for a client-supplied idempotency key."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="idempotency_records",
    )
    key = models.CharField(max_length=255)
    operation = models.CharField(max_length=32)
    response_status = models.PositiveSmallIntegerField(null=True, blank=True)
    response_data = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "banking_idempotencyrecord"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "key"],
                name="uniq_idempotency_user_key",
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.key}"
