# transaction_command.py - Command pattern implementation with Undo/Redo

from abc import ABC, abstractmethod


class ExternalFreelanceIncome:
    """Class for representing external freelance income that needs adaptation."""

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
    """
    Concrete command to apply a transaction to the balance.

    Encapsulates a single financial operation and provides execute() and undo().
    Receives Balance as dependency (dependency injection).
    Does not manage command history - that belongs to TransactionHistory.
    """

    def __init__(self, transaction):
        self.transaction = transaction
        self.previous_balance = None  # Previous balance before execution

    def execute(self, balance):
        """Apply transaction to the provided balance.
        Args: balance (dependency). Returns: new balance."""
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

        # Guardar nuevo balance actual para history
        self.current_balance = balance.get_balance()

        return balance.get_balance()

    def save_state_for_history(self, new_balance):
        """Save current balance state for future undo/redo."""
        self.current_balance = new_balance

    def restore_state(self) -> float:
        """Restore balance to previous state before operation.

        Returns:
            float: The restored balance from previous state.
        """
        if hasattr(self, "previous_balance") and self.previous_balance is not None:
            return self.previous_balance
        return 0.0

    def undo(self, balance) -> bool:
        """Revert effects of executed transaction.

        Args:
            balance (Balance): Balance instance to restore.

        Returns:
            bool: True if undo was successful, False otherwise.
        """
        if hasattr(self, "previous_balance") and self.previous_balance is not None:
            print(f">>> [Command]: Reverting {type(self.transaction).__name__} - restoring to {self.previous_balance:.2f}")
            balance.set_balance(self.previous_balance)
            return True
        return False


class TransactionHistory:
    """
    Invoker: executes commands and manages undo/redo history.
    Maintains separate stacks for undo and redo operations.
    Does not depend directly on Balance - receives Balance as dependency.

    This component implements internal validation of TransactionHistory
    ensuring that operations are not part of the main execution flow,
    but operate as a controlled reversibility layer.
    """

    def __init__(self):
        self._history: list = []  # Stack of executed commands (for undo)
        self._future_commands: list = []  # Stack for redo operations
        self._balance_dependency = None

    def attach_balance(self, balance):
        """Associate the Balance instance for commands."""
        self._balance_dependency = balance

    def execute(self, command):
        """Execute a command through the common interface.

        Args:
            command: TransactionCommand instance to execute.

        Returns:
            bool: True if execution was successful, False otherwise.
        """
        try:
            if self._balance_dependency is None:
                raise ValueError("TransactionHistory: You must assign a Balance instance using attach_balance()")

            # Execute the command
            new_balance = command.execute(self._balance_dependency)

            # Save previous state for undo capability
            command.save_state_for_history(self._balance_dependency.get_balance())

            # Move to main history and clear redo stack
            self._history.append(command)
            self._future_commands.clear()

            print(f">>> TransactionHistory: Command executed. Balance: {new_balance:+.2f} USD")
            return True
        except Exception as e:
            print(f">>> [TransactionHistory]: Error executing command - {e}")
            return False

    def can_undo(self) -> bool:
        """Check if there are commands available for undo."""
        return len(self._history) > 0

    def undo(self) -> bool:
        """Undo the last operation performed.

        Restores balance to previous state.

        Prints confirmation message when successful or unavailable.
        """
        if not self.can_undo():
            print(">>> TransactionHistory: No operations available for undo")
            return False

        try:
            # Get last command from history
            command = self._history.pop()

            # Restore previous state (saved by save_state_for_history)
            restored_balance = command.restore_state()

            # Move to redo stack for potential redo later
            self._future_commands.append(command)

            # Apply restoration to balance
            self._balance_dependency.set_balance(restored_balance)

            print(f">>> TransactionHistory: Undo successful. Balance restored to {restored_balance:+.2f} USD")
            return True
        except Exception as e:
            print(f">>> [TransactionHistory]: Error while undoing - {e}")
            # Reinserir en historial si falla
            self._history.append(command) if "command" in locals() else None
            return False

    def can_redo(self) -> bool:
        """Check if there are commands available for redo."""
        return len(self._future_commands) > 0

    def redo(self) -> bool:
        """Redo the last operation that was undone.

        Restores balance after re-applying the transaction.

        Prints confirmation message when successful or unavailable.
        """
        if not self.can_redo():
            print(">>> TransactionHistory: No operations available for redo")
            return False

        try:
            # Get next command from redo stack - replay most recently undone first
            command = self._future_commands.pop()  # Use pop() instead of pop(0) to get most recent

            # Restore previous state (before undo)
            restored_balance = command.restore_state()

            # Re-apply the transaction
            command.execute(self._balance_dependency)

            # Save new state and move to main history
            command.save_state_for_history(self._balance_dependency.get_balance())
            self._history.append(command)

            print(f">>> TransactionHistory: Redo successful. Balance restored to {restored_balance:+.2f} USD")
            return True
        except Exception as e:
            print(f">>> [TransactionHistory]: Error while redoing - {e}")
            # Reinsert into redo stack if fails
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
