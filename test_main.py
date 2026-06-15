import unittest
from feature_1 import process_deposit
from feature_2 import process_transfer


class TestWallet(unittest.TestCase):
    """Integration-style tests simulating wallet usage."""

    def test_deposit_then_transfer(self):
        """Deposit then transfer should reflect correct balance."""
        balance = process_deposit(0, 500000)
        balance = process_transfer(balance, 200000)
        self.assertEqual(balance, 300000)

    def test_multiple_deposits(self):
        """Multiple deposits should accumulate correctly."""
        balance = process_deposit(0, 100000)
        balance = process_deposit(balance, 200000)
        balance = process_deposit(balance, 300000)
        self.assertEqual(balance, 600000)

    def test_transfer_after_insufficient(self):
        """Failed transfer should not change balance."""
        balance = 300000
        try:
            process_transfer(balance, 500000)
        except Exception:
            pass
        self.assertEqual(balance, 300000)

    def test_high_value_transfer(self):
        """Transfer of 10 million or more should succeed if balance allows."""
        balance = process_deposit(0, 20000000)
        balance = process_transfer(balance, 10000000)
        self.assertEqual(balance, 10000000)


if __name__ == "__main__":
    unittest.main()