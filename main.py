import pytest
import logging
import datetime
logging.basicConfig(
    filename="momo_transactions.log",
    filemode="a",
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    encoding="utf-8",
)
balance = 0 
# Chức năng 1
def input_balance(balance:int) -> int:
    """Thêm tiền vào ví

    Args:
        balance (int): số dư hiện tại

    Returns:
        int: số dư sau khi đã input vào
    """    
    try:
        input_value = int(input("Nhập số tiền bạn muốn thêm vào")) 
    except ValueError:
        logging.info("Giá trị phải là số")
        print("Yêu cầu giá trị phải là số")
        return None
    else :
        if input_value < 0:
            logging.info("Số phải lớn hơn không")
            print("Số phải lớn hơn 0")
            return None

    balance += input_value
    logging.info(f"Đã nạp thành công +{input_value:,} ví hiện tại đang có {balance:,}")
    return balance

# chức năng 2:
def spend_balance(balance:int) -> int:
    """chuyển tiền 

    Args:
        balance (int): số dư hiện tại

    Returns:
        int: số dư sau khi đã chuyển
    """    
    phone = input("Nhập số điện thoại")
    if not phone.isdigit() and len(phone) > 12:
        print("Chỉ được là số và độ dài phải bé hơn 12")
        logging.error("Chỉ được là số và độ dài phải bé hơn 12")
        return None
    try:
        input_value = int(input("Nhập số tiền bạn muốn chuyển: ")) 
    except ValueError:
        logging.error("Giá trị phải là số")
        print("Yêu cầu giá trị phải là số")
        return None
    else :
        if input_value < 0:
            logging.error("Số phải lớn hơn không")
            print("Số phải lớn hơn 0")
            return None
    if input_value > balance:
        logging.info("Tài khoản không đủ tiền")
        print("Tài khoản không đủ tiền")
        return None
    balance -= input_value
    logging.info(f"Đã chuyển thành công cho số điện thoại {phone} số tiền {input_value:,} ví hiện tại đang còn {balance:,}")
    return balance

# chức năng 3:
def display_balance(balance:int) -> None:
    logging.info(f"Số dư hiện tại là {balance}")
    print(f"số dư hiện tại là {balance}")

while True:
    print("""========== VÍ MOMO GIẢ LẬP ==========

1. Nạp tiền vào ví

2. Chuyển tiền

3.  Xem số dư hiện tại

4. Thoát chương trình 

===============================================""")
    user_choice = input("Input your choice")
    match user_choice:
        case "1":
            logging.info("user choice feature_1")
            while True:
                result = input_balance(balance)
                if result is not None:
                    balance = result
                    logging.info("Đã thêm thành công")
                    break
        case "2":
            logging.info("user choice feature_2")
            while True:
                result = spend_balance(balance)
                if result:
                    logging.info("Đã thêm thành công")
                    break
        case "3":
            logging.info("user choice feature_3")
            display_balance(balance)
        case "4":
            logging.info("user choice feature_4")
            print("Out")
            break
        case _:
            print("Input alike 1 - 4")


            