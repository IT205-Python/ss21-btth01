# ft 1 là chức năng để nạp tiền vào ycau có docsting và logging + test py đầy đủ
# chứ năng sẽ nhận vào tham số đại diện cho biến toàn bộ
import logging


logging.basicConfig(
    filename="logging_ft.log",
    filemode="a",
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    encoding="utf-8",
)



balance = 0 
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
while True:
    result = input_balance(balance)
    if result:
        logging.info("Đã thêm thành công")
        break
