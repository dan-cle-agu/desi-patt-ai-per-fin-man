# Adapter pattern implementation for external to internal domain conversion

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


"""Adapts ExternalFreelanceIncome to internal Transaction domain."""


class TransactionAdapter:

    def __init__(self, external_transaction):
        self.external_transaction = external_transaction

    def to_transaction(self) -> Transaction:
        if getattr(self.external_transaction, "typ", None) != "income":
            raise ValueError("Only 'income' transactions are supported")

        return Transaction(
            amount=self.external_transaction.amount,
            category=TransactionCategory.INCOME,
        )

    def get_description(self) -> str:
        """Returns a detailed description of the adapted transaction."""
        if isinstance(self.external_transaction, ExternalFreelanceIncome):
            return (
                f"Freelance income {self.external_transaction.invoice_id}: "
                f"{self.external_transaction.description}"
            )
        return str(self.external_transaction)


class ExternalFreelanceIncome:

    """External domain model for freelance income
    from third-party platforms."""
    def __init__(self, amount: float, invoice_id: str, description: str):
        self.amount = amount
        self.invoice_id = invoice_id
        self.description = description
        self.typ = "income"

    def __str__(self):
        return f"[INCOME] {self.amount:.2f} USD"
