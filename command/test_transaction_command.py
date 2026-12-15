import unittest
from command.transaction_command import TransactionCommand, ApplyTransactionCommand, TransactionHistory
from balance.balance import Balance
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TestApplyTransactionCommand(unittest.TestCase):
    def setUp(self):
        self.balance = Balance()
        self.balance.reset()

    def test_command_execute_income(self):
        self.balance.reset()
        transaction = Transaction(100.0, TransactionCategory.INCOME)
        command = ApplyTransactionCommand(transaction)
        command.execute(self.balance)
        self.assertEqual(self.balance.get_balance(), 100.0)
        print(">>> test_command_execute_income: PASSED")

    def test_command_execute_expense(self):
        self.balance.reset()
        transaction = Transaction(50.0, TransactionCategory.EXPENSE)
        command = ApplyTransactionCommand(transaction)
        command.execute(self.balance)
        self.assertEqual(self.balance.get_balance(), -50.0)
        print(">>> test_command_execute_expense: PASSED (-50.0)")

    def test_command_undo_income(self):
        self.balance.reset()
        transaction = Transaction(100.0, TransactionCategory.INCOME)
        command = ApplyTransactionCommand(transaction)
        command.execute(self.balance)
        self.assertEqual(self.balance.get_balance(), 100.0)
        command.undo(self.balance)
        self.assertEqual(self.balance.get_balance(), 0.0)
        print(">>> test_command_undo_income: PASSED (restored to 0.0)")

    def test_command_undo_expense(self):
        self.balance.reset()
        transaction = Transaction(75.0, TransactionCategory.EXPENSE)
        command = ApplyTransactionCommand(transaction)
        command.execute(self.balance)
        self.assertEqual(self.balance.get_balance(), -75.0)
        command.undo(self.balance)
        self.assertEqual(self.balance.get_balance(), 0.0)
        print(">>> test_command_undo_expense: PASSED (restored to 0.0)")


class TestTransactionHistory(unittest.TestCase):
    def setUp(self):
        self.balance = Balance()
        self.balance.reset()

    def test_history_execute_single_command(self):
        """Test basic execute of single command."""
        history = TransactionHistory()
        history.attach_balance(self.balance)

        transaction = Transaction(200.0, TransactionCategory.INCOME)
        command = ApplyTransactionCommand(transaction)

        result = history.execute(command)
        self.assertTrue(result)
        self.assertEqual(len(history._history), 1)
        self.assertEqual(len(history._future_commands), 0)
        self.assertEqual(self.balance.get_balance(), 200.0)
        print(">>> test_history_execute_single_command: PASSED")

    def test_history_undo_after_execute(self):
        """Test undo after execute."""
        history = TransactionHistory()
        history.attach_balance(self.balance)

        transaction = Transaction(150.0, TransactionCategory.INCOME)
        command = ApplyTransactionCommand(transaction)
        history.execute(command)

        self.assertEqual(self.balance.get_balance(), 150.0)
        result = history.undo()
        self.assertTrue(result)
        self.assertEqual(len(history._history), 0)
        self.assertEqual(len(history._future_commands), 1)
        self.assertEqual(self.balance.get_balance(), 0.0)
        print(">>> test_history_undo_after_execute: PASSED")

    def test_history_redo_after_undo(self):
        """Test redo after undo."""
        history = TransactionHistory()
        history.attach_balance(self.balance)

        transaction = Transaction(100.0, TransactionCategory.INCOME)
        command = ApplyTransactionCommand(transaction)
        history.execute(command)

        # Undo
        history.undo()
        self.assertEqual(self.balance.get_balance(), 0.0)

        # Redo
        result = history.redo()
        self.assertTrue(result)
        self.assertEqual(len(history._history), 1)
        self.assertEqual(len(history._future_commands), 0)
        self.assertEqual(self.balance.get_balance(), 100.0)
        print(">>> test_history_redo_after_undo: PASSED")

    def test_history_execute_clears_redo_stack(self):
        """Test that execute clears redo stack."""
        history = TransactionHistory()
        history.attach_balance(self.balance)

        # Execute and undo to populate redo stack
        tx1 = Transaction(50.0, TransactionCategory.INCOME)
        cmd1 = ApplyTransactionCommand(tx1)
        history.execute(cmd1)
        history.undo()
        self.assertEqual(len(history._future_commands), 1)

        # Execute new command - should clear redo stack
        tx2 = Transaction(100.0, TransactionCategory.EXPENSE)
        cmd2 = ApplyTransactionCommand(tx2)
        history.execute(cmd2)

        self.assertEqual(len(history._future_commands), 0)
        self.assertEqual(len(history._history), 1)
        print(">>> test_history_execute_clears_redo_stack: PASSED")

    def test_history_empty_undo_returns_false(self):
        """Test undo on empty stack."""
        history = TransactionHistory()
        history.attach_balance(self.balance)

        result = history.undo()
        self.assertFalse(result)
        print(">>> test_history_empty_undo_returns_false: PASSED")

    def test_history_empty_redo_returns_false(self):
        """Test redo on empty stack."""
        history = TransactionHistory()
        history.attach_balance(self.balance)

        result = history.redo()
        self.assertFalse(result)
        print(">>> test_history_empty_redo_returns_false: PASSED")

    def test_history_can_undo_and_can_redo(self):
        """Test can_undo and can_redo methods."""
        history = TransactionHistory()
        history.attach_balance(self.balance)

        self.assertFalse(history.can_undo())
        self.assertFalse(history.can_redo())

        tx = Transaction(300.0, TransactionCategory.INCOME)
        cmd = ApplyTransactionCommand(tx)
        history.execute(cmd)
        self.assertTrue(history.can_undo())
        self.assertFalse(history.can_redo())

        history.undo()
        self.assertFalse(history.can_undo())
        self.assertTrue(history.can_redo())
        print(">>> test_history_can_undo_and_can_redo: PASSED")

    def test_history_stack_sizes(self):
        """Test get_future_history_length method."""
        history = TransactionHistory()
        history.attach_balance(self.balance)

        self.assertEqual(len(history._history), 0)
        self.assertEqual(len(history._future_commands), 0)

        for i in range(3):
            tx = Transaction((i + 1) * 50.0, TransactionCategory.INCOME)
            cmd = ApplyTransactionCommand(tx)
            history.execute(cmd)

        self.assertEqual(len(history._history), 3)
        self.assertEqual(len(history._future_commands), 0)

        history.undo()
        self.assertEqual(len(history._history), 2)
        self.assertEqual(len(history._future_commands), 1)
        print(">>> test_history_stack_sizes: PASSED")

    def test_clear_removes_all_commands(self):
        """Test clear() method."""
        history = TransactionHistory()
        history.attach_balance(self.balance)

        for i in range(3):
            tx = Transaction((i + 1) * 25.0, TransactionCategory.INCOME)
            cmd = ApplyTransactionCommand(tx)
            history.execute(cmd)

        self.assertEqual(len(history._history), 3)
        history.clear()
        self.assertEqual(len(history._history), 0)
        self.assertEqual(len(history._future_commands), 0)
        print(">>> test_clear_removes_all_commands: PASSED")


if __name__ == "__main__":
    unittest.main()
