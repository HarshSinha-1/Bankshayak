from .accounts import (
    GET_ACCOUNTS_DEFINITION,
    GetAccountsArguments,
    get_accounts,
)
from .loans import (
    GET_LOANS_DEFINITION,
    GetLoansArguments,
    get_loans,
)
from .service_requests import (
    GET_SERVICE_REQUESTS_DEFINITION,
    GetServiceRequestsArguments,
    get_service_requests,
)
from .transactions import (
    GET_TRANSACTIONS_DEFINITION,
    GetTransactionsArguments,
    get_transactions,
)


TOOL_REGISTRY = {
    "get_accounts": {
        "definition": GET_ACCOUNTS_DEFINITION,
        "handler": get_accounts,
        "serializer": GetAccountsArguments,
    },
    "get_loans": {
        "definition": GET_LOANS_DEFINITION,
        "handler": get_loans,
        "serializer": GetLoansArguments,
    },
    "get_service_requests": {
        "definition": GET_SERVICE_REQUESTS_DEFINITION,
        "handler": get_service_requests,
        "serializer": GetServiceRequestsArguments,
    },
    "get_transactions": {
        "definition": GET_TRANSACTIONS_DEFINITION,
        "handler": get_transactions,
        "serializer": GetTransactionsArguments,
    },
}


def get_tool_definitions():
    return [
        tool["definition"]
        for tool in TOOL_REGISTRY.values()
    ]
