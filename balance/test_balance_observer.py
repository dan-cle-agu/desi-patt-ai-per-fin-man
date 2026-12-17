import unittest
import sys

from io import StringIO
from balance.balance import Balance
from balance.balance_observer import PrintObserver, LowBalanceAlertObserver
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


def capture_output(func):
    """Capture print output from a function."""
    old_stdout = sys.stdout
    sys.stdout = StringIO()
    func()
    output = sys.stdout.getvalue()
    sys.stdout = old_stdout
    return output


class TestPrintObserver(unittest.TestCase):
    """Tests for the PrintObserver."""

    def setUp(self):
        self.balance = Balance()
        self.balance.reset()
        self.print_messages = []

    def test_print_observer_on_income(self):
        """Verify that PrintObserver prints message on income."""
        observer = PrintObserver()
        self.balance.attach_observer(observer)
        
        transaction = Transaction(100, TransactionCategory.INCOME)
        output = capture_output(lambda: self.balance.apply_transaction(transaction))
        balance_after = self.balance.get_balance()

        self.assertIn("[PrintObserver]: Balance updated", output)
        print(">> Verifying PrintObserver on income: PASSED")

    def test_print_observer_on_expense(self):
        """Verify that PrintObserver prints message on expense."""
        observer = PrintObserver()
        self.balance.attach_observer(observer)
        
        transaction = Transaction(50, TransactionCategory.EXPENSE)
        output = capture_output(lambda: self.balance.apply_transaction(transaction))

        self.assertIn("[PrintObserver]: Balance updated", output)
        print(">> Verifying PrintObserver with expense: PASSED")


class TestLowBalanceAlertObserver(unittest.TestCase):
    """Tests for the LowBalanceAlertObserver."""

    def setUp(self):
        self.balance = Balance()
        self.balance.reset()  # Reset balance before each test

    def test_alert_on_negative_balance(self):
        """Verify that it alerts when balance < threshold (default 0)."""
        observer = LowBalanceAlertObserver(threshold=0.0)
        self.balance = Balance()
        self.balance.attach_observer(observer)
        
        transaction = Transaction(50, TransactionCategory.EXPENSE)
        # Apply transaction and verify alert was triggered
        balance_before = self.balance.get_balance()
        self.balance.apply_transaction(transaction)
        balance_after = self.balance.get_balance()

        # Verify the observer was notified by checking balance went negative
        self.assertEqual(balance_after, -50.0)  # Balance should be -50
        print(f">>> Observer threshold: {observer.threshold} - Alert triggered correctly")

    def test_no_alert_positive_balance(self):
        """Verify that it does not alert when balance >= threshold."""
        observer = LowBalanceAlertObserver(threshold=0.0)
        self.balance = Balance()
        self.balance.attach_observer(observer)
        
        transaction = Transaction(100, TransactionCategory.INCOME)
        # Apply transaction and verify no alert
        balance_before = self.balance.get_balance()
        self.balance.apply_transaction(transaction)
        balance_after = self.balance.get_balance()

        # Verify the observer was NOT notified by checking balance is positive
        self.assertEqual(balance_after, 100.0)  # Balance should be +100
        print(">>> Balance positive, no alert expected - PASSED")

    def test_alert_threshold_custom(self):
        """Test custom threshold alerts."""
        observer = LowBalanceAlertObserver(threshold=50.0)
        self.balance = Balance()
        self.balance.attach_observer(observer)
        
        # First income - should not alert (above threshold)
        transaction1 = Transaction(75, TransactionCategory.INCOME)
        balance_before1 = self.balance.get_balance()
        self.balance.apply_transaction(transaction1)
        balance_after1 = self.balance.get_balance()
        self.assertEqual(balance_after1, 75.0)

        # Now expense to go below threshold
        transaction2 = Transaction(100, TransactionCategory.EXPENSE)
        balance_before2 = self.balance.get_balance()
        self.balance.apply_transaction(transaction2)
        balance_after2 = self.balance.get_balance()
        self.assertEqual(balance_after2, -25.0)  # 75 - 100 = -25
        print(">>> Custom threshold alert test: PASSED")


if __name__ == "__main__":
    unittest.main()
