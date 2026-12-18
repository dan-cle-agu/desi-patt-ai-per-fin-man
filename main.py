"""This module serves as the entry point for the program."""

from balance.balance import Balance
from balance.balance_observer import PrintObserver, LowBalanceAlertObserver
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from command.transaction_command import (
    ApplyTransactionCommand,
    TransactionHistory,
    ExternalFreelanceIncome,
)
from transaction.transaction_adapter import TransactionAdapter


def main():
    print("=" * 70)
    print("DEMO: Demonstration of 4 Architectural Patterns")
    print("=" * 70)
    print()

    # Create Balance (Singleton)
    balance = Balance()
    print(f">>> Singleton created: {balance.summary()}")
    print()

    # Register observers for the Observer pattern
    printObserver = PrintObserver()
    lowBalanceAlert = LowBalanceAlertObserver(  # noqa: E501
        threshold=100  # Alert if balance < -100
    )

    balance.attach_observer(printObserver)
    balance.attach_observer(lowBalanceAlert)
    print()

    # Verify that the singleton variable `balance`
    # is the same as Balance() call
    print(f">>> Singleton verified: {balance is Balance()}")
    print()

    # Demo Adapter: Converts ExternalFreelanceIncome to Transaction
    freelance_income = ExternalFreelanceIncome(  # noqa: E501
        amount=1200, invoice_id="INV-98765", description="Mobile App Project"
    )
    adapter = TransactionAdapter(freelance_income)
    adapted_transaction = adapter.to_transaction()
    balance.apply_transaction(adapted_transaction)
    print(f">>> Adapter: {adapted_transaction}")

    personal_expense = Transaction(1300, category=TransactionCategory.EXPENSE)
    balance.apply_transaction(personal_expense)
    print()

    # Demo Command with Undo/Redo
    balance.reset()

    history = TransactionHistory()
    history.attach_balance(balance)  # Associate Balance as dependency

    t1 = Transaction(100, TransactionCategory.INCOME)
    cmd1 = ApplyTransactionCommand(t1)

    # Execute command - the Command pattern manages validation internally
    success = history.execute(cmd1)
    print(f">>> Command execute: {balance.get_balance():+f}")

    # Automatically undo - logic occurs behind the scenes in TransactionHistory
    history.undo()  # Restores balance to previous state (0.00 USD)
    print(f">>> Balance after undo: {balance.get_balance():+f}")

    # Verify that undo restored the balance correctly
    assert balance.get_balance() == 0.0, "Undo did not restore the balance correctly"  # noqa: E501
    print(">>> Undo successful: balance restored correctly to 0.00 USD")

    t2 = Transaction(50, TransactionCategory.INCOME)
    cmd2 = ApplyTransactionCommand(t2)

    # Execute second command
    success = history.execute(cmd2)
    print(f">>> Command execute 2nd time: {balance.get_balance():+f}")

    # Automatically undo - logic occurs behind the scenes in TransactionHistory
    history.undo()
    print(f">>> Balance after 2nd undo: {balance.get_balance():+f}")

    # Redo automatically - re-applies the undone command
    history.redo()  # Re-applies the command and returns balance to 50.00 USD
    print(f">>> Command redo: {balance.get_balance():+f}")

    # Verify that redo correctly re-applied the transaction
    assert balance.get_balance() == 50.0, "Redo did not re-apply the transaction correctly"  # noqa: E501
    print(">>> Redo successful!")

    print()
    print("Demonstration of Command Pattern with Undo/Redo completed.")


if __name__ == "__main__":
    main()
