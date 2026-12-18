# transaction_command.py - Command pattern implementation with Undo/Redo

from abc import ABC, abstractmethod


class ExternalFreelanceIncome:
    """Class for representing external freelance income
    that needs adaptation."""

    def __init__(self, amount: float, invoice_id: str, description: str):
        self.amount = amount
        self.invoice_id = invoice_id
        self.description = description
        self.typ = "income"

    def __str__(self):
        return f"[INCOME] {self.amount:.2f} USD"


class TransactionCommand(ABC):
    """Abstract interface for financial transaction commands."""

    @abstractmethod
    def execute(self, balance):
        """Execute the command operation. Balance is passed as dependency."""
        pass

    @abstractmethod
    def undo(self, balance) -> bool:
        """Undo operation by restoring the previous balance state."""
        pass


class ApplyTransactionCommand(TransactionCommand):
    """Concrete command to apply a transaction to the balance.
    Encapsulates a single financial operation and provides
    execute() and undo().
    Receives Balance as dependency (dependency injection).
    Does not manage command history - that belongs to
    TransactionHistory.
    """

    def __init__(self, transaction):
        self.transaction = transaction
        self.previous_balance = None  # Previous balance before execution

    def execute(self, balance):
        """Execute the command operation. Balance is passed as dependency."""
        self.previous_balance = balance.get_balance()
        if hasattr(self.transaction, "category"):
            if self.transaction.category.name == "INCOME":
                balance.add_income(self.transaction.amount)
            else:
                balance.add_expense(abs(self.transaction.amount))
        elif self.transaction.amount > 0:
            balance.add_income(self.transaction.amount)
        else:
            balance.add_expense(abs(self.transaction.amount))
        self.current_balance = balance.get_balance()
        return balance.get_balance()

    def save_state_for_history(self, new_balance):
        """Save current balance state for future undo/redo."""
        self.current_balance = new_balance

    def restore_state(self) -> float:
        """Restore balance to previous state before operation."""
        if hasattr(self, "previous_balance") and self.previous_balance is not None:  # noqa: E501
            return self.previous_balance
        return 0.0

    def undo(self, balance) -> bool:
        """Undo operation by restoring the previous balance state."""
        if hasattr(self, "previous_balance") and self.previous_balance is not None:  # noqa: E501
            print(
                f">>> [Command]: Reverting "
                f"{type(self.transaction).__name__} - restoring to "
                f"{self.previous_balance:.2f}"
            )
            balance.set_balance(self.previous_balance)
            return True
        return False


class TransactionHistory:
    """Invoker: executes commands and manages undo/redo history."""

    def __init__(self):
        self._history = []
        self._future_commands = []
        self._balance_dependency = None

    def attach_balance(self, balance):
        """Associate the Balance instance for commands."""
        self._balance_dependency = balance

    def execute(self, command):
        """Execute a command through the common interface."""
        try:
            if self._balance_dependency is None:  # noqa: E501
                raise ValueError(
                    "TransactionHistory: You must assign a Balance instance "
                    f"using attach_balance()"
                )
            new_balance = command.execute(self._balance_dependency)
            command.save_state_for_history(
                self._balance_dependency.get_balance()
            )
            self._history.append(command)
            self._future_commands.clear()
            print(
                f">>> TransactionHistory: Command executed. "
                f"Balance: {new_balance:+.2f} USD"
            )
            return True
        except Exception as e:
            print(f">>> [TransactionHistory]: Error executing command - {e}")
            return False

    def can_undo(self) -> bool:
        """Check if there are commands available for undo."""
        return len(self._history) > 0

    def undo(self) -> bool:
        """Undo the last operation performed."""
        if not self.can_undo():
            print(">>> TransactionHistory: No operations available for undo")
            return False
        try:
            command = self._history.pop()
            restored_balance = command.restore_state()
            self._future_commands.append(command)
            self._balance_dependency.set_balance(restored_balance)
            print(
                f">>> TransactionHistory: Undo successful. "
                f"Balance restored to {restored_balance:+.2f} USD"
            )
            return True
        except Exception as e:
            print(f">>> [TransactionHistory]: Error while undoing - {e}")
            if "command" in locals():  # noqa: E501
                self._history.append(command)
            return False

    def can_redo(self) -> bool:
        """Check if there are commands available for redo."""
        return len(self._future_commands) > 0

    def redo(self) -> bool:
        """Redo the last operation that was undone."""
        if not self.can_redo():  # noqa: E501
            print(">>> TransactionHistory: No operations available for redo")
            return False
        try:
            command = self._future_commands.pop()
            restored_balance = command.restore_state()
            command.execute(self._balance_dependency)
            command.save_state_for_history(
                self._balance_dependency.get_balance()
            )
            self._history.append(command)
            print(
                f">>> TransactionHistory: Redo successful. "
                f"Balance restored to {restored_balance:+.2f} USD"
            )
            return True
        except Exception as e:
            print(f">>> [TransactionHistory]: Error while redoing - {e}")
            self._future_commands.append(command)
            return False

    def clear(self) -> None:
        """Clear both history stacks."""
        self._history.clear()
        self._future_commands.clear()

    def get_history_length(self) -> int:
        """Get length of undo history."""
        return len(self._history)

    def get_future_history_length(self) -> int:
        """Get length of redo history."""
        return len(self._future_commands)
