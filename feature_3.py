import logging

logger = logging.getLogger(__name__)


def handle_check_balance(balance):
    """Display the current wallet balance.

    Args:
        balance (int): Current wallet balance in VND.
    """
    print("SỐ DƯ VÍ MOMO".center(40, "-"))
    print(f"Số dư hiện tại: {balance:,} VND.")
    logger.info("Balance checked. Current balance: %s VND.", balance)
