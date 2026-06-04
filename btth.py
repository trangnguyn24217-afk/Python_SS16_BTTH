# ==============================
# HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI
# ==============================

blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def display_inventory(inventory):
    print("\n--- DANH SÁCH KHO MÁU ---")

    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print(f"{'Mã Túi':<8} | {'Người Hiến':<20} | {'Nhóm Máu':<8} | {'Thể Tích':<10} | {'Ngày Hết Hạn'}")
    print("-" * 75)

    total_volume = 0

    for bag in inventory:
        parts = bag.split("-")

        bag_id = parts[0]
        donor = parts[1]

        if len(parts) == 6:
            blood_type = parts[2] + "-"
            volume = parts[3]
            expiry = parts[4]
        else:
            blood_type = parts[2]
            volume = parts[3]
            expiry = parts[4]

        total_volume += int(volume)

        print(
            f"{bag_id:<8} | {donor:<20} | {blood_type:<8} | {volume + ' ml':<10} | {expiry}"
        )

    print("-" * 75)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    bag_id = input("Nhập mã túi máu mới: ").strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for bag in inventory:
        if bag.split("-")[0] == bag_id:
            print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    donor = input("Nhập tên người hiến: ").strip().title()

    if donor == "":
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    volume_input = input("Nhập thể tích (ml): ").strip()

    if not volume_input.isdigit():
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    volume = int(volume_input)

    if volume <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = "-".join([
        bag_id,
        donor,
        blood_type,
        str(volume),
        expiry
    ])

    inventory.append(new_bag)

    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")
    print("\nDữ liệu đã lưu:")
    print(new_bag)


def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for i in range(len(inventory)):
        parts = inventory[i].split("-")

        if parts[0] == bag_id:
            new_expiry = input("Nhập ngày hết hạn mới: ").strip()

            parts[-1] = new_expiry

            inventory[i] = "-".join(parts)

            print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")
            return

    print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")


def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for i in range(len(inventory)):
        if inventory[i].split("-")[0] == bag_id:
            inventory.pop(i)

            print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")
            return

    print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")


def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")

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
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break

        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()