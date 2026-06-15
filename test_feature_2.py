import unittest
from feature_2 import process_transfer


class TestTransfer(unittest.TestCase):
    """Unit tests for transfer logic."""

    def test_transfer_success(self):
        """Valid transfer should decrease balance correctly."""
        result = process_transfer(500000, 200000)
        self.assertEqual(result, 300000)

    def test_transfer_insufficient_balance(self):
        """Transfer exceeding balance should raise Exception."""
        with self.assertRaises(Exception):
            process_transfer(300000, 500000)

    def test_transfer_invalid_negative(self):
        """Negative amount should raise ValueError."""
        with self.assertRaises(ValueError):
            process_transfer(500000, -50000)

    def test_transfer_invalid_zero(self):
        """Zero amount should raise ValueError."""
        with self.assertRaises(ValueError):
            process_transfer(500000, 0)

    def test_transfer_exact_balance(self):
        """Transfer exact balance should result in zero."""
        result = process_transfer(500000, 500000)
        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()