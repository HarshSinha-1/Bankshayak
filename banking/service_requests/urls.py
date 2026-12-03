from django.urls import path

from . import views

urlpatterns = [
    path(
        "customers/<str:customer_code>/service-requests/",
        views.customer_service_requests,
        name="customer-service-requests",
    ),
    path(
        "service-requests/",
        views.service_request_create,
        name="service-request-create",
    ),
]
