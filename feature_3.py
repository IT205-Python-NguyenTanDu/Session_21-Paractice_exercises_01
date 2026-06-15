import logging
wallet = 0

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)
def handle_check_balance(balance):
    """Display current wallet balance.

    Args:
        balance: int
    """
    print("SỐ DƯ VÍ MOMO".center(20, "-"))
    print(f"Số dư hiện tại: {balance:,} VND.")
    logging.info(f"Balance checked. Current Balance: {balance}")