import unittest

from feature_1 import process_deposit
from exceptions import InvalidAmountError


class TestDeposit(unittest.TestCase):
    """Unit tests for deposit logic."""

    def test_deposit_success(self):
        """Valid deposit into zero balance should return correct total."""
        result = process_deposit(0, 500_000)
        self.assertEqual(result, 500_000)

    def test_deposit_adds_to_existing_balance(self):
        """Deposit should accumulate on top of an existing balance."""
        result = process_deposit(200_000, 300_000)
        self.assertEqual(result, 500_000)

    def test_deposit_invalid_negative(self):
        """Negative amount should raise InvalidAmountError."""
        with self.assertRaises(InvalidAmountError):
            process_deposit(0, -100_000)

    def test_deposit_invalid_zero(self):
        """Zero amount should raise InvalidAmountError."""
        with self.assertRaises(InvalidAmountError):
            process_deposit(0, 0)


if __name__ == "__main__":
    unittest.main()
