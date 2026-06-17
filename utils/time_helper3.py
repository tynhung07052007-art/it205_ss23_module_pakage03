from datetime import datetime, timedelta

def calculate_eta(flight_id, flight_list):
    for flight in flight_list:
        if flight["flight_id"] == flight_id:
            depart_time = datetime.strptime(flight["depart_time"], "%Y-%m-%d %H:%M:%S")
            eta_time = depart_time + timedelta(minutes=flight["duration_min"])
            print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
            print(f"-> Chuyến bay {flight_id} cất cánh lúc: {flight['depart_time']}")
            print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_time}")
            return
    print(">> Không tìm thấy mã chuyến bay!")
