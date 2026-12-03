from django.db import models

from ..accounts.models import Accounts


class Transactions(models.Model):
    transaction_id = models.UUIDField(primary_key=True)
    reference_number = models.CharField(max_length=40, unique=True)
    account = models.ForeignKey(
        Accounts,
        models.DO_NOTHING,
        db_column="account_id",
        related_name="transactions",
    )
    transaction_type = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    description = models.CharField(max_length=250, blank=True, null=True)
    transaction_status = models.CharField(max_length=20)
    occurred_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "transactions"
        ordering = ["-occurred_at"]

    def __str__(self):
        return self.reference_number
