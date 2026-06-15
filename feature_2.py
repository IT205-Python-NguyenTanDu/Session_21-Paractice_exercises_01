import logging
wallet = 100000000

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def process_transfer(balance, amount):
    """Calculate new balance after transfer.

    Args:
        balance: int
        amount: int

    Returns:
        balance: int

    Raises:
        ValueError: If amount is zero or negative.
        Exception: If balance is insufficient.
    """
    if amount <= 0:
        raise ValueError("InvalidAmountError")
    if amount > balance:
        raise Exception("InsufficientBalanceError")
    return balance - amount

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

def get_phone(prompt):
    """Get the recipient's phone number.

    Args:
        prompt: str

    Returns:
        phone: str
    """    
    phone = input(prompt)
    if not (phone.isdigit() and len(phone) == 10):
        print("[LỖI]: Số điện thoại không hợp lệ.")
        return None
    return phone

def handle_transfer(balance):
    """Process money transfers

    Args:
        balance: int
    """    
    phone = get_phone("Nhập số điện thoại người nhận: ")
    if phone is None:
        return balance
    
    amount = get_amount("Nhập số tiền cần chuyển: ")

    if amount <= 0:
        logging.error(
            f"InvalidAmountError: Attempted to process {amount:,} VND."
        )
        print("[LỖI]: Số tiền giao dịch phải lớn hơn 0.")
        return balance
    if amount > balance:
        logging.error(
            f"InsufficientBalanceError: Attempted to transfer {amount:,} with balance {balance:,} VND."
        )   
        print("Giao dịch thất bại: Số dư của bạn không đủ.")
        return balance
    if amount >= 10000000:
        logging.warning(
            f"High value transaction detected: {amount:,} VND to {phone}"
        )
    balance -= amount
    logging.info(
        f"Transfer successful: -{amount:,} VND to {phone}. Current Balance: {balance:,}"
    )
    print(f"Chuyển tiền thành công tới số điện thoại {phone}.")
    print(f"Số tiền đã chuyển: {amount:,} VND.")
    print(f"Số dư còn lại: {balance:,} VND.") 
    return balance
