from flights_data import flights
from core.logictics1 import show_flights_and_logistics
from core.manager2 import add_new_flight
from utils.time_helper3 import calculate_eta
from utils.file_helper4 import create_log_folder

def main():
    while True:
        print("*" * 60)
        print("\n          HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION         \n")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("*" * 60)
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
        except ValueError:
            print(">> Lỗi: Vui lòng nhập số từ 1-5.")
            continue
        if choice == 1:
            show_flights_and_logistics(flights)
        elif choice == 2:
            add_new_flight(flights)
        elif choice == 3:
            flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
            calculate_eta(flight_id, flights)
        elif choice == 4:
            create_log_folder()
        elif choice == 5:
            print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
            break
        else:
            print(">> Lỗi: Vui lòng nhập số từ 1-5.")
if __name__ == "__main__":
    main()
