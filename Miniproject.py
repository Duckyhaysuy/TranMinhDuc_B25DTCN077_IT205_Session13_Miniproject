parking_lot = []


MOTORBIKE_PRICE = 5000
CAR_PRICE = 10000

next_id = 1

while True:
    print("\n========== SMART PARKING SYSTEM ==========")
    print("1. Check-in xe")
    print("2. Báo cáo danh sách xe")
    print("3. Tìm kiếm xe")
    print("4. Check-out xe")
    print("5. Thoát hệ thống")
    print("==========================================")

    try:
        choice = int(input("Nhập lựa chọn của bạn: "))
    except:
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue

    if choice < 1 or choice > 5:
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue

    if choice == 1:

        while True:
            plate = input("Nhập biển số xe: ").strip().upper()

            if plate == "":
                print("[Lỗi]: Biển số không được để trống!")
                continue
            duplicate = False

            for vehicle in parking_lot:
                if vehicle["plate"] == plate:
                    duplicate = True
                    break

            if duplicate:
                print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
            else:
                break

        while True:
            try:
                vehicle_type = int(input("Nhập loại xe (1: Xe máy, 2: Ô tô): "))

                if vehicle_type != 1 and vehicle_type != 2:
                    print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                    continue
                break
            except:
                print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")

        while True:
            try:
                entry_time = int(input("Nhập giờ vào bãi (0-24): "))

                if entry_time < 0 or entry_time > 24:
                    print("[Lỗi]: Giờ vào không hợp lệ!")
                    continue

                break

            except:
                print("[Lỗi]: Giờ vào phải là số nguyên!")

        vehicle = {
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        }

        parking_lot.append(vehicle)
        print(f"\n[Thành công]: Xe [{plate}] đã được đăng ký vào bãi.")
        next_id += 1

    elif choice == 2:

        if len(parking_lot) == 0:
            print("\n[Thông báo]: Bãi xe hiện đang trống!")
        else:
            print("\n================ DANH SÁCH XE ĐANG ĐỖ ================")
            print(f"{'ID':<5}{'BIỂN SỐ':<20}{'LOẠI XE':<15}{'GIỜ VÀO':<10}")

            for vehicle in parking_lot:

                if vehicle["type"] == 1:
                    type_name = "Xe máy"
                else:
                    type_name = "Ô tô"

                print(
                    f"{vehicle['id']:<5}"
                    f"{vehicle['plate']:<20}"
                    f"{type_name:<15}"
                    f"{vehicle['entry_time']:<10}"
                )

    elif choice == 3:

        if len(parking_lot) == 0:
            print("\n[Thông báo]: Bãi xe hiện đang trống!")
            continue

        search_plate = input("Nhập biển số cần tìm: ").strip().upper()

        if search_plate == "":
            print("[Lỗi]: Biển số không được để trống!")
            continue

        found_vehicle = None

        for vehicle in parking_lot:
            if vehicle["plate"] == search_plate:
                found_vehicle = vehicle
                break

        if found_vehicle:
            print("\n===== THÔNG TIN XE =====")
            print(found_vehicle)
        else:
            print(f"[Lỗi]: Không tìm thấy biển số [{search_plate}] trong hệ thống!")

    elif choice == 4:

        if len(parking_lot) == 0:
            print("\n[Thông báo]: Bãi xe hiện đang trống!")
            continue

        checkout_plate = input("Nhập biển số cần check-out: ").strip().upper()

        if checkout_plate == "":
            print("[Lỗi]: Biển số không được để trống!")
            continue

        found_vehicle = None

        for vehicle in parking_lot:
            if vehicle["plate"] == checkout_plate:
                found_vehicle = vehicle
                break

        if found_vehicle is None:
            print(f"[Lỗi]: Không tìm thấy biển số [{checkout_plate}] trong hệ thống!")
            continue

        while True:
            try:
                exit_time = int(input("Nhập giờ ra bãi: "))

                if exit_time < found_vehicle["entry_time"]:
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                    continue
                break
            except:
                print("[Lỗi]: Giờ ra phải là số nguyên!")

        total_hours = exit_time - found_vehicle["entry_time"]

        if found_vehicle["type"] == 1:
            total_fee = total_hours * MOTORBIKE_PRICE
            vehicle_name = "Xe máy"
        else:
            total_fee = total_hours * CAR_PRICE
            vehicle_name = "Ô tô"

        print("\n========== HÓA ĐƠN THANH TOÁN ==========")
        print(f"Biển số xe : {found_vehicle['plate']}")
        print(f"Loại xe    : {vehicle_name}")
        print(f"Giờ vào    : {found_vehicle['entry_time']}")
        print(f"Giờ ra     : {exit_time}")
        print(f"Số giờ gửi : {total_hours}")
        print(f"Tổng phí   : {total_fee:,} VNĐ")

        parking_lot.remove(found_vehicle)
        print(f"\n[Thành công]: Xe [{checkout_plate}] đã check-out khỏi bãi.")

    elif choice == 5:
        print("\nĐã thoát chương trình. Tạm biệt!")
        break

