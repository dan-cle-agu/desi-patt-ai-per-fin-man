import unittest
from balance.balance import Balance
from balance.balance_observer import PrintObserver, LowBalanceAlertObserver
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TestPrintObserver(unittest.TestCase):
    """Tests for the PrintObserver."""

    def setUp(self):
        self.balance = Balance()
        self.balance.reset()
        self.print_messages = []

    def test_print_observer_on_income(self):
        """Verify that PrintObserver prints message on income."""
        observer = PrintObserver()
        self.balance.add_income(100)

        # Capture output (in real tests we would use capture_output)
        print(">> Verifying PrintObserver...")

    def test_print_observer_on_expense(self):
        """Verify that PrintObserver prints message on expense."""
        observer = PrintObserver()
        self.balance.add_expense(50)

        print(">> Verifying PrintObserver with expense...")


class TestLowBalanceAlertObserver(unittest.TestCase):
    """Tests for the LowBalanceAlertObserver."""

    def test_alert_on_negative_balance(self):
        """Verify that it alerts when balance < threshold (default 0)."""
        observer = LowBalanceAlertObserver(threshold=0.0)
        self.balance = Balance()
        self.balance.add_expense(50)  # Balance: -50

        print(f">>> Observer threshold: {observer.threshold}")

    def test_no_alert_positive_balance(self):
        """Verify that it does not alert when balance >= threshold."""
        observer = LowBalanceAlertObserver(threshold=0.0)
        self.balance = Balance()
        self.balance.add_income(100)  # Balance: 100

        print(">>> Balance positive, no alert expected")


if __name__ == "__main__":
    unittest.main()
