# transaction.py

from transaction.transaction_category import TransactionCategory


class Transaction:
    """Represents a financial transaction with an amount and category."""

    def __init__(self, amount, category: TransactionCategory):
        self.amount = amount
        self.category = category

    def __str__(self):
        return f"[{self.category.name}] {abs(self.amount):.2f} USD"

    def __eq__(self, other):
        """Check equality based on absolute value and category."""
        if not isinstance(other, Transaction):
            return False
        return (
            abs(self.amount) == abs(other.amount)
            and self.category == other.category
        )

    def __repr__(self):
        """Return a string representation of the transaction."""
        return (
            f"Transaction(amount={self.amount}, "
            f"category={self.category.name})"
        )
