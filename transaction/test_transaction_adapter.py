import unittest

from transaction.transaction_category import TransactionCategory
from transaction.transaction_adapter import (
    TransactionAdapter,
    ExternalFreelanceIncome,  # noqa: E501
)


class TestTransactionAdapter(unittest.TestCase):
    def test_adapter_converts_freelance_income(self):
        ext_txn = ExternalFreelanceIncome(
            500,
            "INV-12345",
            "Website development"
        )
        adapter = TransactionAdapter(ext_txn)
        txn = adapter.to_transaction()

        self.assertEqual(txn.amount, 500)
        self.assertEqual(txn.category, TransactionCategory.INCOME)
        print(">>> test_adapter_converts_freelance_income: PASSED")

    def test_adapter_get_description(self):
        ext_txn = ExternalFreelanceIncome(
            750,
            "INV-67890",
            "Mobile app design"
        )
        adapter = TransactionAdapter(ext_txn)
        description = adapter.get_description()

        self.assertIn("Freelance income", description)
        self.assertIn("INV-67890", description)
        self.assertIn("Mobile app design", description)
        print(
            f">>> test_adapter_get_description: PASSED ({description})"
        )

    def test_adapter_raises_on_invalid_type(self):
        adapter = TransactionAdapter(type("Fake", (), {"typ": "expense"})())

        with self.assertRaises(ValueError) as context:
            adapter.to_transaction()

        self.assertIn("income", str(context.exception).lower())
        print(">>> test_adapter_raises_on_invalid_type: PASSED")

    def test_external_freelance_income_direct(self):
        ext_txn = ExternalFreelanceIncome(
            300,
            "INV-11111",
            "Consulting"
        )
        adapter = TransactionAdapter(ext_txn)
        txn = adapter.to_transaction()

        self.assertEqual(txn.amount, 300)
        self.assertEqual(str(txn), "[INCOME] 300.00 USD")
        print(
            ">>> test_external_freelance_income_direct: "
            f"PASSED (str) {str(txn)}"
        )

    def test_adapter_str_representation(self):
        ext_txn = ExternalFreelanceIncome(
            1000,
            "INV-99999",
            "Big project"
        )
        adapter = TransactionAdapter(ext_txn)
        description = adapter.get_description()

        self.assertIn("Freelance income INV-99999", description)
        print(">>> test_adapter_str_representation: PASSED")


if __name__ == "__main__":
    unittest.main()
