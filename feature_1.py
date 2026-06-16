import logging

from exceptions import InvalidAmountError

logger = logging.getLogger(__name__)


def process_deposit(balance, amount):
    """Calculate new balance after deposit.

    Args:
        balance (int): Current wallet balance in VND.
        amount (int): Amount to deposit in VND.

    Returns:
        int: Updated balance after deposit.

    Raises:
        InvalidAmountError: If amount is zero or negative.
    """
    if amount <= 0:
        raise InvalidAmountError(f"Deposit amount must be positive, got {amount}.")
    return balance + amount


def get_amount(prompt):
    """Prompt the user to enter a valid integer amount.

    Args:
        prompt (str): Message displayed to the user.

    Returns:
        int: Validated integer entered by the user.
    """
    while True:
        try:
            return int(input(prompt))
        except ValueError as e:
            logger.error("get_amount ValueError: %s", e)
            print("[LỖI]: Vui lòng nhập số tiền hợp lệ.")


def handle_deposit(balance):
    """Handle the deposit workflow: prompt, validate, update balance.

    Args:
        balance (int): Current wallet balance in VND.

    Returns:
        int: Updated balance after a successful deposit, or unchanged balance on error.
    """
    print("NẠP TIỀN VÀO VÍ".center(40, "-"))
    amount = get_amount("Nhập số tiền cần nạp: ")

    try:
        balance = process_deposit(balance, amount)
    except InvalidAmountError as e:
        logger.error("InvalidAmountError: %s", e)
        print("[LỖI]: Số tiền giao dịch phải lớn hơn 0.")
        return balance

    logger.info("Deposit successful: +%s VND. Current balance: %s VND.", amount, balance)
    print(f"Nạp tiền thành công: +{amount:,} VND.")
    print(f"Số dư hiện tại: {balance:,} VND.")
    return balance
