import unittest

from balance.balance import Balance
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TestBalance(unittest.TestCase):
    """Tests for the Singleton Pattern Balance."""

    def setUp(self):
        self.balance = Balance()
        self.balance.reset()

    def test_initial_balance(self):
        """Verify initial balance is 0.0."""
        self.assertEqual(self.balance.get_balance(), 0.0)
        print(">>> test_initial_balance: PASSED")

    def test_singleton_instance(self):
        """Verify that Balance follows the Singleton pattern."""
        balance1 = Balance()
        balance2 = Balance()
        self.assertIs(balance1, balance2)
        print(">>> test_singleton_instance: PASSED (balance1 == balance2)")

    def test_add_income(self):
        """Verify add_income increments correctly."""
        self.balance.add_income(100)
        self.assertEqual(self.balance.get_balance(), 100)
        print(">>> test_add_income: PASSED (100)")

    def test_add_expense(self):
        """Verify add_expense decrements correctly."""
        self.balance.reset()
        self.balance.add_expense(40)
        self.assertEqual(self.balance.get_balance(), -40)
        print(">>> test_add_expense: PASSED (-40)")

    def test_apply_transaction_income(self):
        """Verify apply_transaction with INCOME."""
        t = Transaction(150, TransactionCategory.INCOME)
        self.balance.apply_transaction(t)
        self.assertEqual(self.balance.get_balance(), 150)
        print(">>> test_apply_transaction_income: PASSED (150)")

    def test_apply_transaction_expense(self):
        """Verify apply_transaction with EXPENSE."""
        t = Transaction(60, TransactionCategory.EXPENSE)
        self.balance.apply_transaction(t)
        self.assertEqual(self.balance.get_balance(), -60)
        print(">>> test_apply_transaction_expense: PASSED (-60)")

    def test_reset(self):
        """Verify reset() restores balance to 0.0."""
        self.balance.add_income(100)
        self.balance.add_expense(50)
        self.assertEqual(self.balance.get_balance(), 50)
        self.balance.reset()
        self.assertEqual(self.balance.get_balance(), 0.0)
        print(">>> test_reset: PASSED (0.0)")

    def test_summary(self):
        """Verify summary() returns correct string."""
        self.balance.add_income(1000)
        self.balance.add_expense(200)
        summary = self.balance.summary()
        self.assertIn("Net Balance:", summary)
        self.assertIn("+800.00", summary)
        print(f">>> test_summary: PASSED ({summary})")

    def test_str_representation(self):
        """Verify that Balance is represented correctly."""
        self.balance.reset()
        self.assertEqual(str(Balance()), "Net Balance: +0.00 USD")
        self.balance.add_income(500)
        self.assertEqual(str(Balance()), "Net Balance: +500.00 USD")
        print(">>> test_str_representation: PASSED")


if __name__ == "__main__":
    unittest.main()
