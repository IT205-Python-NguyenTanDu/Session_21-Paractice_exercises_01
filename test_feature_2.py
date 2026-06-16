import unittest

from feature_2 import process_transfer
from exceptions import InvalidAmountError, InsufficientBalanceError


class TestTransfer(unittest.TestCase):
    """Unit tests for transfer logic."""

    def test_transfer_success(self):
        """Valid transfer should decrease balance by the correct amount."""
        result = process_transfer(500_000, 200_000)
        self.assertEqual(result, 300_000)

    def test_transfer_exact_balance(self):
        """Transferring the exact balance should result in zero."""
        result = process_transfer(500_000, 500_000)
        self.assertEqual(result, 0)

    def test_transfer_insufficient_balance(self):
        """Transfer exceeding balance should raise InsufficientBalanceError."""
        with self.assertRaises(InsufficientBalanceError):
            process_transfer(300_000, 500_000)

    def test_transfer_invalid_negative(self):
        """Negative amount should raise InvalidAmountError."""
        with self.assertRaises(InvalidAmountError):
            process_transfer(500_000, -50_000)

    def test_transfer_invalid_zero(self):
        """Zero amount should raise InvalidAmountError."""
        with self.assertRaises(InvalidAmountError):
            process_transfer(500_000, 0)


if __name__ == "__main__":
    unittest.main()
