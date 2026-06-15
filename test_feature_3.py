import unittest
from unittest.mock import patch
from io import StringIO
from feature_3 import handle_check_balance


class TestCheckBalance(unittest.TestCase):
    """Unit tests for check balance feature."""

    def test_display_zero_balance(self):
        """Should display zero balance correctly."""
        with patch("sys.stdout", new=StringIO()) as output:
            handle_check_balance(0)
            self.assertIn("0", output.getvalue())

    def test_display_positive_balance(self):
        """Should display positive balance correctly."""
        with patch("sys.stdout", new=StringIO()) as output:
            handle_check_balance(500000)
            self.assertIn("500,000", output.getvalue())

    def test_balance_not_modified(self):
        """handle_check_balance should not modify balance."""
        balance = 500000
        handle_check_balance(balance)
        self.assertEqual(balance, 500000)


if __name__ == "__main__":
    unittest.main()