import unittest
from unittest.mock import patch
from io import StringIO

from feature_3 import handle_check_balance


class TestCheckBalance(unittest.TestCase):
    """Unit tests for check balance feature."""

    def test_display_zero_balance(self):
        """Should display '0' when balance is zero."""
        with patch("sys.stdout", new=StringIO()) as output:
            handle_check_balance(0)
            self.assertIn("0", output.getvalue())

    def test_display_positive_balance(self):
        """Should display formatted amount when balance is positive."""
        with patch("sys.stdout", new=StringIO()) as output:
            handle_check_balance(500_000)
            self.assertIn("500,000", output.getvalue())

    def test_balance_not_modified(self):
        """handle_check_balance must not mutate the balance variable."""
        balance = 500_000
        handle_check_balance(balance)
        self.assertEqual(balance, 500_000)


if __name__ == "__main__":
    unittest.main()
