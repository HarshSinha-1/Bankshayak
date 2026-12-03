from django.urls import path

from . import views

urlpatterns = [
    path(
        "customers/<str:customer_code>/transactions/",
        views.customer_transactions,
        name="customer-transactions",
    ),
    path(
        "transactions/<str:reference_number>/",
        views.transaction_detail,
        name="transaction-detail",
    ),
]
