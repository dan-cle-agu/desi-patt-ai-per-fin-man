# balance_observer.py - Observer pattern implementation with 2 implementations

from abc import ABC, abstractmethod


class IBalanceObserver(ABC):
    """
    Interface for balance observers.

    Defines the contract for classes that want to receive notifications
    when the balance changes (Observer pattern).
    """

    @abstractmethod
    def update(self, balance: float, transaction):
        """Handle balance updates.

        Args:
            balance: New balance value as float.
            transaction: The recently applied transaction.

        Raises:
            NotImplementedError: If implementation does not define this method.
        """
        raise NotImplementedError("Subclasses must implement update method.")


class PrintObserver(IBalanceObserver):
    """
    Observer that prints balance update messages.

    Simple implementation for demonstrating the Observer pattern,
    showing each balance change in the console.
    """

    def update(self, balance: float, transaction):
        """Print balance update message.

        Args:
            balance: New balance value as float.
            transaction: The transaction that caused the change.
        """

        print(
            f">>> [PrintObserver]: Balance updated to "
            f"{balance:+.2f} USD by: {transaction}"
        )


class LowBalanceAlertObserver(IBalanceObserver):
    """
    Observer that alerts when balance falls below threshold.

    Implements balance monitoring to detect critical situations,
    emitting configurable threshold-based alerts (Low Balance Alert).
    """

    def __init__(self, threshold: float = 0.0):
        """Initialize the observer with a configurable threshold.

        Args:
            threshold: Minimum balance threshold (default 0.0).
        """
        self.threshold = threshold
        print(
            f">>> [LowBalanceAlertObserver] Initializing "
            f"Observer with threshold of {threshold:+.2f}"
        )

    def update(self, balance: float, transaction):
        """Alert if balance falls below threshold.

        Args:
            balance: New balance value as float.
            transaction: The transaction that caused the change.
        """
        if balance < self.threshold:
            print(
                f">>> [LowBalanceAlertObserver]: ALERT! "
                f"Balance {balance:+.2f} USD is below threshold "
                f"{self.threshold:.2f} USD by {transaction}!"
            )
