from django.urls import path

from . import views

urlpatterns = [
    path(
        "customers/<str:customer_code>/loans/",
        views.customer_loans,
        name="customer-loans",
    ),
    path("loans/", views.loan_create, name="loan-create"),
]
