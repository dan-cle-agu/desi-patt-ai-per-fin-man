import unittest

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TestTransaction(unittest.TestCase):
    """Pruebas del modelo Transaction."""

    def test_initialization(self):
        """Verificar inicialización correcta de Transaction."""
        t = Transaction(100.0, TransactionCategory.INCOME)
        self.assertEqual(t.amount, 100.0)
        self.assertEqual(t.category, TransactionCategory.INCOME)
        print(">>> test_initialization: PASADO")

    def test_str_representation(self):
        """Verificar que __str__ devuelve string legible."""
        t = Transaction(150.0, TransactionCategory.INCOME)
        expected = "[INCOME] 150.00 USD"
        self.assertEqual(str(t), expected)

        t_expense = Transaction(75.0, TransactionCategory.EXPENSE)
        expected_expense = "[EXPENSE] 75.00 USD"
        self.assertEqual(str(t_expense), expected_expense)
        print(">>> test_str_representation: PASADO")

    def test_repr(self):
        """Verificar que __repr__ devuelve string técnico."""
        t = Transaction(200.0, TransactionCategory.INCOME)
        expected = "Transaction(amount=200.0, category=INCOME)"
        self.assertEqual(repr(t), expected)
        print(">>> test_repr: PASADO")

    def test_equality_same_category_same_amount(self):
        """Verificar igualdad con misma categoría y monto absoluto."""
        t1 = Transaction(100.0, TransactionCategory.INCOME)
        t2 = Transaction(100.0, TransactionCategory.INCOME)
        self.assertTrue(t1 == t2)
        print(">>> test_equality_same: PASADO")

    def test_equality_different_categories(self):
        """Verificar que categorías distintas dan False."""
        t1 = Transaction(100.0, TransactionCategory.INCOME)
        t2 = Transaction(100.0, TransactionCategory.EXPENSE)
        self.assertFalse(t1 == t2)
        print(">>> test_equality_different_categories: PASADO")

    def test_equality_different_amounts(self):
        """Verificar que montos distintos dan False."""
        t1 = Transaction(100.0, TransactionCategory.INCOME)
        t2 = Transaction(50.0, TransactionCategory.INCOME)
        self.assertFalse(t1 == t2)
        print(">>> test_equality_different_amounts: PASADO")

    def test_instantiation_negative_amount(self):
        """Verificar que monto negativo es válido."""
        t = Transaction(-75.0, TransactionCategory.INCOME)
        self.assertEqual(t.amount, -75.0)
        print(">>> test_instantiation_negative_amount: PASADO")


if __name__ == "__main__":
    unittest.main()
