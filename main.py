import logging

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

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

def handle_check_balance(balance):
    """Display current wallet balance.

    Args:
        balance: int
    """
    print("SỐ DƯ VÍ MOMO".center(20, "-"))
    print(f"Số dư hiện tại: {balance:,} VND.")
    logging.info(f"Balance checked. Current Balance: {balance}")

def main():
    wallet = 0
    while True:
        print("VÍ MOMO GIẢ LẬP ".center(50,"="))
        print("1. Nạp tiền vào ví")
        print("2. Chuyển tiền")
        print("3. Xem số dư hiện tại")
        print("4. Thoát chương trình")
        print("="*50)

        user_choice = input("Chọn chức năng (1-4): ")

        match user_choice:
            case "1":
                wallet = handle_deposit(wallet)
            case "2":
                wallet = handle_transfer(wallet)
            case "3":
               handle_check_balance(wallet)
            case "4":
                print("Cảm ơn bạn đã sử dụng dịch vụ")
                logging.info("System shutdown")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()