from django.db import models

from ..models import Customers


class Accounts(models.Model):
    account_id = models.UUIDField(primary_key=True)
    account_number = models.CharField(max_length=24, unique=True)
    customer = models.ForeignKey(
        Customers,
        models.DO_NOTHING,
        db_column="customer_id",
        related_name="accounts",
    )
    account_type = models.CharField(max_length=20)
    balance = models.DecimalField(max_digits=14, decimal_places=2)
    currency = models.CharField(max_length=3)
    account_status = models.CharField(max_length=20)
    opened_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "accounts"

    def __str__(self):
        return self.account_number
