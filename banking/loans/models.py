from django.db import models

from ..models import Customers


class Loans(models.Model):
    loan_id = models.UUIDField(primary_key=True)
    customer = models.ForeignKey(
        Customers,
        models.DO_NOTHING,
        db_column="customer_id",
        related_name="loans",
    )
    loan_type = models.CharField(max_length=30)
    principal_amount = models.DecimalField(max_digits=14, decimal_places=2)
    annual_interest_rate = models.DecimalField(max_digits=5, decimal_places=2)
    tenure_months = models.IntegerField()
    outstanding_amount = models.DecimalField(max_digits=14, decimal_places=2)
    loan_status = models.CharField(max_length=20)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "loans"

    def __str__(self):
        return f"{self.loan_type} - {self.customer.full_name}"
