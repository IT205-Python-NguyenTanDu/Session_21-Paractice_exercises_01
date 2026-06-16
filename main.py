import logging

from logger import setup_logging
from feature_1 import handle_deposit
from feature_2 import handle_transfer
from feature_3 import handle_check_balance

logger = logging.getLogger(__name__)


def main():
    setup_logging()
    wallet = 0

    while True:
        print("VÍ MOMO GIẢ LẬP".center(50, "="))
        print("1. Nạp tiền vào ví")
        print("2. Chuyển tiền")
        print("3. Xem số dư hiện tại")
        print("4. Thoát chương trình")
        print("=" * 50)

        user_choice = input("Chọn chức năng (1-4): ").strip()

        match user_choice:
            case "1":
                wallet = handle_deposit(wallet)
            case "2":
                wallet = handle_transfer(wallet)
            case "3":
                handle_check_balance(wallet)
            case "4":
                print("Cảm ơn bạn đã sử dụng dịch vụ.")
                logger.info("Application shutdown by user.")
                break
            case _:
                print("[LỖI]: Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")


if __name__ == "__main__":
    main()
