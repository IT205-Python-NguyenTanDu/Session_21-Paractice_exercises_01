import logging
wallet = 0

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def process_deposit(balance, amount):
    """Calculate new balance after deposit.

    Args:
        balance: int
        amount: int

    Returns:
        balance: int

    Raises:
        ValueError: If amount is zero or negative.
    """
    if amount <= 0:
        raise ValueError("InvalidAmountError")
    return balance + amount

def get_amount(prompt):
    """Get the amount the user enters.

    Args:
        prompt: str

    Returns:
        value: int
    """    
    while True:
        try:
            return int(input(prompt))
        except ValueError as e:
            logging.error(f"ValueError: {e}")
            print("[LỖI]: Vui lòng nhập số tiền hợp lệ")

def handle_deposit(balance):
    """Process the deposited funds.

    Args:
        balance: int

    Returns:
        balance: int
    """    
    print("NẠP TIỀN VÀO VÍ".center(20,"-"))
    amount = get_amount("Nhập số tiền cần nạp: ")

    if amount <= 0:
        logging.error(
            f"InvalidAmountError: Attempted to process {amount:,} VND."
        )
        print("[LỖI]: Số tiền giao dịch phải lớn hơn 0")
        return balance

    balance += amount
    logging.info(f"Deposit successful: +{amount:,} VND. Current Balance: {balance:,}")
    print(f"Nạp tiền thành công: +{amount:,} VND.")
    print(f"Số dư hiện tại: {balance:,} VND.")
    return balance