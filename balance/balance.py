# balance.py - Singleton pattern implementation for managing balances

from typing import List
from transaction.transaction_category import TransactionCategory


class Balance:
    """
    Singleton class for tracking net balance.

    Guarantees a single instance throughout the application, implementing
    the Singleton pattern via __new__ and instance control.
    """

    _instance = None
    _observers: List = []  # Registered observers list

    def __new__(cls):
        """
        Magic method for implementing Singleton.

        If an instance already exists, returns the existing one;
        otherwise creates a new one.

        Returns:
            Unique instance of Balance (or the existing one).
        """
        if cls._instance is None:
            print(">>> Balance: Creating new instance...")
            cls._instance = super().__new__(cls)
            # Reset on creation of new instance
            cls._instance._balance = 0.0
            cls._instance._observers = []  # Reset observers for testing
        else:
            print(">>> Balance: Reusing existing instance.")
        return cls._instance

    def __init__(self):
        """
        Initialize the balance (called each time a new instance is created).

        Calls reset() here to ensure clean state.
        """
        if self._balance == 0.0:  # Only initialize if first time
            pass

    def attach_observer(self, observer):
        """
        Register an observer to receive change notifications.

        Args:
            observer: Object implementing IBalanceObserver.

        Registers the observer and prints confirmation message.
        """
        if observer not in self._observers:
            self._observers.append(observer)
            print(f">>> [Balance]: Registered {type(observer).__name__}")

    def detach(self, observer):
        """
        Unregister an observer.

        Args:
            observer: Object implementing IBalanceObserver.

        Removes the observer and prints confirmation message.
        """
        if observer in self._observers:
            self._observers.remove(observer)
            print(f">>> [Observer]: Removed {type(observer).__name__}")

    def notify(self, balance: float, transaction):
        """
        Notify all observers of a balance change.

        Observer pattern implementation - notifies after applying transaction.

        Args:
            balance: New balance value.
            transaction: The recently applied transaction.
        """
        for observer in self._observers:
            observer.update(balance, transaction)

    def reset(self):
        """
        Reset net balance to zero.

        Useful for resetting the accounting system.

        Prints confirmation message when executed.
        """
        print(">>> Balance: Resetting balance to 0.0")
        self._balance = 0.0

    def add_income(self, amount: float):
        """
        Add income to net balance.

        Args:
            amount: Income amount (must be positive).

        Prints confirmation message when executed.
        """
        print(f">>> Balance: Adding income of {amount:.2f} USD")
        self._balance += amount

    def add_expense(self, amount: float):
        """
        Subtract expense from net balance.

        Args:
            amount: Expense amount (must be positive).

        Prints confirmation message when executed.
        """
        print(f">>> Balance: Subtracting expense of {amount:.2f} USD")
        self._balance -= amount

    def apply_transaction(self, transaction):
        """
        Apply a transaction to update the balance.

        Args:
            transaction (Transaction): The transaction to apply.

        Raises:
            ValueError: If category is unknown.

        Notifies observers after applying the transaction.
        """
        old_balance = self._balance

        if transaction.category == TransactionCategory.INCOME:
            self.add_income(transaction.amount)
        elif transaction.category == TransactionCategory.EXPENSE:
            self.add_expense(transaction.amount)  # Use negative value directly
        else:
            raise ValueError(f"Unknown category: {transaction.category}")

        new_balance = self._balance

        # Notify observers of the change (Observer pattern)
        self.notify(new_balance, transaction)

    def get_balance(self) -> float:
        """
        Get current net balance.

        Returns:
            Current net balance as float.
        """
        return self._balance

    def set_balance(self, amount: float):
        """
        Set balance to a specific value.

        Args:
            amount: New balance (can be negative).
        """
        print(f">>> Balance: Setting balance to {amount:.2f} USD")
        self._balance = amount

        """
        Return a readable representation of the balance.

        Returns:
            String in format "Net Balance: {amount} USD".
        """
        return f"Net Balance: {self._balance:+.2f} USD"

    def __str__(self):
        """Return a readable representation of the balance.

        Returns:
            String in format 'Net Balance: {amount} USD'.
        """
        return self.summary()

    def summary(self) -> str:
        """
        Return a string summary of current state.

        Returns:
            Readable string representing the current net balance value.
        """
        return f"Net Balance: {self._balance:+.2f} USD"


# Singleton global (optional, for testing convenience)
_instance = None


def get_balance():
    """
    Helper function to get the unique Balance instance.

    Useful for creating a reference without using constructor directly.

    Returns:
        The unique Balance instance.
    """
    if Balance._instance is None:
        print(">>> get_balance(): Creating unique instance...")
        Balance._instance = Balance()
    return Balance._instance
