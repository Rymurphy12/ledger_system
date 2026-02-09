from decimal import Decimal
from enum import Enum
from uuid import UUID

class TransactionType(Enum):
    DEBIT = 1
    CREDIT = 2

class TransactionEntry:
    account_id: UUID
    amount: Decimal
    type: TransactionType

class LedgerTransaction:
    id: UUID
    reference: str



