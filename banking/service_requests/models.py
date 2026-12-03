from django.db import models

from ..models import Customers


class ServiceRequests(models.Model):
    request_id = models.UUIDField(primary_key=True)
    ticket_number = models.CharField(max_length=30, unique=True)
    customer = models.ForeignKey(
        Customers,
        models.DO_NOTHING,
        db_column="customer_id",
        related_name="service_requests",
    )
    category = models.CharField(max_length=40)
    description = models.TextField()
    priority = models.CharField(max_length=10)
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "service_requests"
        ordering = ["-created_at"]

    def __str__(self):
        return self.ticket_number
