import math

def show_flights_and_logistics(flight_list):
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for index, flight in enumerate(flight_list, start=1):
        water_boxes = math.ceil(flight["passengers"] / 10)
        print(f"{index}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | "
              f"Số khách: {flight['passengers']} | Dự phòng: {water_boxes} thùng nước.")
