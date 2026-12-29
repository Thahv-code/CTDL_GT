"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def in_thu_tu(thu_tu):
    """In danh sách hành khách theo thứ tự lên máy bay."""
    # Không còn khách chờ thì in thông báo riêng
    if not thu_tu:
        print("Không còn khách chờ")
        return
    for thu_tu_so, passenger in enumerate(thu_tu, start=1):
        print(f"{thu_tu_so}. {passenger[0]} | {passenger[1]} | ghế {passenger[2]}")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Danh sách hành khách theo thứ tự check-in
    passengers = make_passengers()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-4): ").strip()

        if lua_chon == "1":
            # Chỉ xem trên bản sao đã xếp, không đổi danh sách check-in
            thu_tu = boarding_order(passengers)
            in_thu_tu(thu_tu)

        elif lua_chon == "2":
            ma_ve = input("Mã vé: ")
            nhom = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            ghe = input("Ghế: ")
            try:
                ma_da_check_in = check_in(passengers, ma_ve, nhom, ghe)
            except ValueError as loi:
                print(f"Lỗi: {loi}")
            else:
                print(f"Đã check-in {ma_da_check_in}")

        elif lua_chon == "3":
            k_text = input("Số khách: ")
            try:
                ma_duoc_moi = board(passengers, k_text)
            except ValueError as loi:
                print(f"Lỗi: {loi}")
            else:
                print("Mời lên máy bay: " + ", ".join(ma_duoc_moi))

        elif lua_chon == "4":
            print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
