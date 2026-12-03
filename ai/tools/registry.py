from .accounts import (
    GET_ACCOUNTS_DEFINITION,
    GetAccountsArguments,
    get_accounts,
)


TOOL_REGISTRY = {
    "get_accounts": {
        "definition": GET_ACCOUNTS_DEFINITION,
        "handler": get_accounts,
        "serializer": GetAccountsArguments,
    },
}


def get_tool_definitions():
    return [
        tool["definition"]
        for tool in TOOL_REGISTRY.values()
    ]