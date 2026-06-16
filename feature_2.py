import logging

from exceptions import InvalidAmountError, InsufficientBalanceError

logger = logging.getLogger(__name__)

HIGH_VALUE_THRESHOLD = 10_000_000


def process_transfer(balance, amount):
    """Calculate new balance after a transfer.

    Args:
        balance (int): Current wallet balance in VND.
        amount (int): Amount to transfer in VND.

    Returns:
        int: Updated balance after transfer.

    Raises:
        InvalidAmountError: If amount is zero or negative.
        InsufficientBalanceError: If amount exceeds current balance.
    """
    if amount <= 0:
        raise InvalidAmountError(f"Transfer amount must be positive, got {amount}.")
    if amount > balance:
        raise InsufficientBalanceError(
            f"Insufficient balance: tried to transfer {amount}, balance is {balance}."
        )
    return balance - amount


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


def get_phone(prompt):
    """Prompt the user to enter a valid 10-digit phone number.

    Args:
        prompt (str): Message displayed to the user.

    Returns:
        str | None: Valid phone string, or None if invalid.
    """
    phone = input(prompt).strip()
    if not (phone.isdigit() and len(phone) == 10):
        logger.warning("Invalid phone number entered: '%s'.", phone)
        print("[LỖI]: Số điện thoại không hợp lệ.")
        return None
    return phone


def handle_transfer(balance):
    """Handle the transfer workflow: prompt, validate, update balance.

    Args:
        balance (int): Current wallet balance in VND.

    Returns:
        int: Updated balance after a successful transfer, or unchanged balance on error.
    """
    print("CHUYỂN TIỀN".center(40, "-"))
    phone = get_phone("Nhập số điện thoại người nhận: ")
    if phone is None:
        return balance

    amount = get_amount("Nhập số tiền cần chuyển: ")

    try:
        new_balance = process_transfer(balance, amount)
    except InvalidAmountError as e:
        logger.error("InvalidAmountError: %s", e)
        print("[LỖI]: Số tiền giao dịch phải lớn hơn 0.")
        return balance
    except InsufficientBalanceError as e:
        logger.error("InsufficientBalanceError: %s", e)
        print("Giao dịch thất bại: Số dư của bạn không đủ.")
        return balance

    if amount >= HIGH_VALUE_THRESHOLD:
        logger.warning(
            "High-value transaction: -%s VND to %s. Balance after: %s VND.",
            amount, phone, new_balance,
        )

    logger.info(
        "Transfer successful: -%s VND to %s. Current balance: %s VND.",
        amount, phone, new_balance,
    )
    print(f"Chuyển tiền thành công tới số điện thoại {phone}.")
    print(f"Số tiền đã chuyển: {amount:,} VND.")
    print(f"Số dư còn lại: {new_balance:,} VND.")
    return new_balance
