import logging


def show_menu():
    print("\n" + "=" * 60)
    print("SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN")
    print("=" * 60)
    print("1. Xem danh sách thiết bị giám sát")
    print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
    print("3. Kích hoạt trạng thái cảnh báo quá tải")
    print("4. Tính tổng lượng điện & Chi phí năng lượng")
    print("5. Thoát chương trình")
    print("=" * 60)


def find_device_by_id(devices, device_id):
    for device in devices:
        if device["id"] == device_id:
            return device
    return None


def input_non_negative_number(message):
    while True:
        try:
            value = int(input(message))

            if value < 0:
                print("Lỗi: Giá trị phải >= 0.")
                continue

            return value

        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ.")


def show_devices(devices):
    if not devices:
        print("\nHỆ THỐNG CHƯA CÓ DỮ LIỆU THIẾT BỊ.\n")
        return

    print("\n{:<8}{:<25}{:<15}{:<15}{:<15}".format(
        "ID",
        "LOCATION",
        "OLD_INDEX",
        "NEW_INDEX",
        "STATUS"
    ))

    print("-" * 78)

    for device in devices:
        print(
            "{:<8}{:<25}{:<15}{:<15}{:<15}".format(
                device["id"],
                device["location"],
                device["old_index"],
                device["new_index"],
                device["status"]
            )
        )


def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị.")
        logging.error("ERR-E01 - Device not found: %s", device_id)
        return

    old_index = input_non_negative_number("Nhập chỉ số cũ: ")

    while True:
        new_index = input_non_negative_number("Nhập chỉ số mới: ")

        if new_index < old_index:
            print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ.")
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    logging.info(
        "Cập nhật chỉ số thành công cho thiết bị %s",
        device_id
    )

    print("Cập nhật dữ liệu thành công.")


def activate_overload_warning(devices):
    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị.")
        logging.error("ERR-E01 - Device not found: %s", device_id)
        return

    if device["status"] == "Overload":
        print("ERR-E04: Thiết bị đã ở trạng thái Overload.")
        return

    consumption = (
        device["new_index"] -
        device["old_index"]
    )

    if consumption > 5000:
        device["status"] = "Overload"

        logging.warning(
            "THIẾT BỊ %s ĐÃ CHUYỂN SANG TRẠNG THÁI OVERLOAD",
            device_id
        )

        print("Kích hoạt cảnh báo quá tải thành công.")
    else:
        print("Thiết bị chưa vượt ngưỡng 5000 kWh.")


def calculate_energy_financials(devices):
    total_consumption = 0

    for device in devices:
        total_consumption += (
            device["new_index"] -
            device["old_index"]
        )

    unit_price = 3000

    total_cost = total_consumption * unit_price

    discount_percent = 0

    if total_consumption >= 50000:
        discount_percent = 3

    final_cost = total_cost * (1 - discount_percent / 100)

    return (
        total_consumption,
        discount_percent,
        final_cost
    )


def show_financial_report(devices):
    total_consumption, discount_percent, final_cost = (
        calculate_energy_financials(devices)
    )

    print("\n===== BÁO CÁO NĂNG LƯỢNG =====")
    print(f"Tổng điện tiêu thụ : {total_consumption:,} kWh")
    print(f"Chiết khấu áp dụng : {discount_percent}%")
    print(f"Tổng tiền phải trả : {final_cost:,.0f} VND")


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Normal"
        },
        {
            "id": "M03",
            "location": "Factory C",
            "old_index": 5000,
            "new_index": 65000,
            "status": "Normal"
        }
    ]

    while True:
        show_menu()

        try:
            choice = int(
                input("Mời chọn chức năng (1-5): ")
            )

            if choice == 1:
                show_devices(devices)

            elif choice == 2:
                update_indices(devices)

            elif choice == 3:
                activate_overload_warning(devices)

            elif choice == 4:
                show_financial_report(devices)

            elif choice == 5:
                print("Cảm ơn đã sử dụng Smart Energy Monitor.")
                break

            else:
                print("Vui lòng chọn từ 1 đến 5.")

        except ValueError:
            print("Lỗi: Vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()