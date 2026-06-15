import unittest
from feature_1 import process_deposit


class TestDeposit(unittest.TestCase):
    """Unit tests for deposit logic."""

    def test_deposit_success(self):
        """Valid deposit should increase balance correctly."""
        result = process_deposit(0, 500000)
        self.assertEqual(result, 500000)

    def test_deposit_adds_to_existing_balance(self):
        """Deposit should add to existing balance."""
        result = process_deposit(200000, 300000)
        self.assertEqual(result, 500000)

    def test_deposit_invalid_negative(self):
        """Negative amount should raise ValueError."""
        with self.assertRaises(ValueError):
            process_deposit(0, -100000)

    def test_deposit_invalid_zero(self):
        """Zero amount should raise ValueError."""
        with self.assertRaises(ValueError):
            process_deposit(0, 0)


if __name__ == "__main__":
    unittest.main()