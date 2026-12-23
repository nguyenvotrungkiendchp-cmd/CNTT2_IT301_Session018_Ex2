"""chuong trinh menu quan ly lo thuoc pharmacity"""
from han_dung import make_lots, add_lot, sort_by_expiry, next_to_sell, expired


def show_menu():
    """in menu chinh"""
    print()
    print("===== PHARMACITY - LÔ THUỐC THEO HẠN DÙNG =====")
    print("1. Xem lô theo hạn dùng")
    print("2. Nhập lô mới")
    print("3. Xuất lô hết hạn trước")
    print("4. Lô đã hết hạn tính đến ngày")
    print("5. Thoát")


def show_lots(lots):
    """in danh sach lo thuoc"""
    for code, drug, date_text in lots:
        print(f"{code} | {drug} | {date_text}")


def main():
    """chay menu den khi nguoi dung thoat"""
    lots = make_lots()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            ordered_lots = sort_by_expiry(lots)
            if len(ordered_lots) == 0:
                print("Kho trống")
            else:
                show_lots(ordered_lots)
        elif choice == "2":
            code = input("Mã lô: ")
            drug = input("Tên thuốc: ")
            date_text = input("Hạn dùng (YYYY-MM-DD): ")
            try:
                new_code = add_lot(lots, code, drug, date_text)
                print("Đã nhập lô " + new_code)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            try:
                lot = next_to_sell(lots)
                print(f"Xuất lô {lot[0]} ({lot[1]}, hạn {lot[2]})")
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "4":
            date_text = input("Ngày kiểm tra (YYYY-MM-DD): ")
            try:
                old_lots = expired(lots, date_text)
                if len(old_lots) == 0:
                    print("Không có lô hết hạn")
                else:
                    show_lots(old_lots)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "5":
            print(f"Còn {len(lots)} lô trong kho. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
