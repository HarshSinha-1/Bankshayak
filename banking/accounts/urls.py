from django.urls import path

from . import views

urlpatterns = [
    path("accounts/", views.account_list, name="account-list"),
    path("accounts/me/", views.accounts_me, name="accounts-me"),
    path(
        "accounts/<str:account_number>/",
        views.account_detail,
        name="account-detail",
    ),
    path(
        "accounts/<str:account_number>/balance/",
        views.account_balance,
        name="account-balance",
    ),
    path(
        "customers/<str:customer_code>/accounts/",
        views.customer_accounts,
        name="customer-accounts",
    ),
    path(
        "accounts/<str:account_number>/deposit/",
        views.account_deposit,
        name="account-deposit",
    ),
    path(
        "accounts/<str:account_number>/withdraw/",
        views.account_withdraw,
        name="account-withdraw",
    ),
    path(
        "accounts/<str:account_number>/transfer/",
        views.account_transfer,
        name="account-transfer",
    ),
]
