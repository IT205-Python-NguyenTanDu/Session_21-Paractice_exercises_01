class InvalidAmountError(ValueError):
    """Raised when a transaction amount is zero or negative."""


class InsufficientBalanceError(Exception):
    """Raised when the wallet balance is less than the requested transfer amount."""
