import unittest

from feature_1 import process_deposit
from feature_2 import process_transfer
from exceptions import InsufficientBalanceError


class TestWallet(unittest.TestCase):
    """Integration-style tests simulating real wallet usage."""

    def test_deposit_then_transfer(self):
        """Deposit followed by transfer should yield correct remaining balance."""
        balance = process_deposit(0, 500_000)
        balance = process_transfer(balance, 200_000)
        self.assertEqual(balance, 300_000)

    def test_multiple_deposits(self):
        """Repeated deposits should accumulate to the correct total."""
        balance = process_deposit(0, 100_000)
        balance = process_deposit(balance, 200_000)
        balance = process_deposit(balance, 300_000)
        self.assertEqual(balance, 600_000)

    def test_transfer_after_insufficient_does_not_change_balance(self):
        """A failed transfer must not alter the balance."""
        balance = 300_000
        try:
            process_transfer(balance, 500_000)
        except InsufficientBalanceError:
            pass
        self.assertEqual(balance, 300_000)

    def test_high_value_transfer(self):
        """High-value transfer should succeed when balance is sufficient."""
        balance = process_deposit(0, 20_000_000)
        balance = process_transfer(balance, 10_000_000)
        self.assertEqual(balance, 10_000_000)


if __name__ == "__main__":
    unittest.main()
