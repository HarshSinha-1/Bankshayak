# Bank Sahayak API

Django REST API for customer banking data with token authentication.

> Full team reference — setup, architecture, data model, every endpoint, money
> movement rules, the AI assistant, testing, and troubleshooting — lives in
> [DOCUMENTATION.md](DOCUMENTATION.md).

## Money movement endpoints

All mutation endpoints require an `Idempotency-Key` header. Reusing the same
key for the same operation replays the original response instead of moving
money twice. Keys are scoped per user.

| Method | Endpoint                                     | Who                           | Body                                                              |
| ------ | -------------------------------------------- | ----------------------------- | ----------------------------------------------------------------- |
| POST   | `/api/accounts/<account_number>/deposit/`  | Staff admin only              | `{"amount": "100.00", "description": "Cash deposit"}`           |
| POST   | `/api/accounts/<account_number>/withdraw/` | Customer (own account only)   | `{"amount": "50.00", "description": "ATM"}`                     |
| POST   | `/api/accounts/<account_number>/transfer/` | Customer (own source account) | `{"destination_account_number": "SB100002", "amount": "25.00"}` |

Example request:

```http
POST /api/accounts/SB100001/withdraw/ HTTP/1.1
Authorization: Token <token>
Idempotency-Key: 7f3c9a21-withdrawal-001
Content-Type: application/json

{"amount": "50.00"}
```

A transfer writes two linked transactions (`TRANSFER_OUT` on the source and
`TRANSFER_IN` on any destination account in the system). Only active accounts
are eligible, currencies must match for transfers, and withdrawals/transfers
are rejected when funds are insufficient.

## Account read endpoints

| Method | Endpoint                                | Who      | Purpose                     |
| ------ | --------------------------------------- | -------- | --------------------------- |
| GET    | `/api/accounts/me/`                     | Customer | List of the user's accounts |
| GET    | `/api/accounts/{account_number}/`       | Customer | Individual account details  |
| GET    | `/api/accounts/{account_number}/balance/` | Customer | Current account balance    |

## Transaction read endpoints (no CRUD)

- `GET /api/customers/<customer_code>/transactions/` — supports filters:
  `transaction_type`, `transaction_status`, `account_number`, `date_from`,
  `date_to`, `min_amount`, `max_amount`.
- `GET /api/transactions/<reference_number>/` — detail. Customers see only
  their own transactions; staff can view any.

## Loan and service request creation

| Method | Endpoint                  | Who      | Purpose                                    |
| ------ | ------------------------- | -------- | ------------------------------------------ |
| POST   | `/api/loans/`             | Customer | Create a loan request; status is `PENDING` |
| POST   | `/api/service-requests/`  | Customer | Create a service request; status is `OPEN` and a `ticket_number` is generated |

Both endpoints resolve the customer from the authenticated user and return
`201` with the created record.

## Setup

```bash
# activate the project's .venv first
python manage.py migrate
python manage.py create_deposit_admin    # creates BANK_ADMIN; prints password once
python manage.py verify_operations       # rollback-safe money-movement checks
```

The banking ledger tables (`customers`, `accounts`, `transactions`, `loans`,
`service_requests`) are owned externally (`managed = False`), so their schema
is not created by Django migrations.
