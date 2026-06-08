blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]



def find_index(inventory, bag_id):
    for i in range(len(inventory)):
        if inventory[i].split("-")[0] == bag_id:
            return i
    return -1


def display_inventory(inventory):
    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    total = 0

    print("--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("-" * 60)

    for item in inventory:
        parts = item.split("-")
        volume = int(parts[3])
        total += volume

        print(f"{parts[0]:6} | {parts[1]:15} | {parts[2]:8} | {parts[3]} ml | {parts[4]}")

    print("-" * 60)
    print("Tổng thể tích máu trong kho:", total, "ml")



def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    bag_id = input("Nhập mã túi máu mới: ").strip().upper()
    if bag_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for item in inventory:
        if item.startswith(bag_id):
            print(f"Lỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    name = input("Nhập tên người hiến: ").strip().replace("-", " ").title()
    if name == "":
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()


    while True:
        vol = input("Nhập thể tích (ml): ").strip()
        if vol.isdigit() and int(vol) > 0:
            vol = int(vol)
            break
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    record = "-".join([bag_id, name, blood_type, str(vol), expiry])
    inventory.append(record)

    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")
    print(record)


def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if bag_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    idx = find_index(inventory, bag_id)

    if idx == -1:
        print(f"Lỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    parts = inventory[idx].split("-")

    new_date = input("Nhập ngày hết hạn mới: ").strip()

    parts[4] = new_date

    inventory[idx] = "-".join(parts)

    print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")


def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    if bag_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    idx = find_index(inventory, bag_id)

    if idx == -1:
        print(f"Lỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    parts = inventory.pop(idx)
    name = parts.split("-")[1]

    print(f"Thành công: Đã xuất túi máu {bag_id} khỏi kho!")



def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_inventory(blood_inventory)
        elif choice == "2":
            add_blood_bag(blood_inventory)
        elif choice == "3":
            update_expiry(blood_inventory)
        elif choice == "4":
            remove_blood_bag(blood_inventory)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()