"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def in_lich_chieu(rows, so_luot):
    """In danh sách suất đã xếp và số lượt xếp."""
    for show in rows:
        # Suất còn 0 ghế thì in "Hết vé", ngược lại in số ghế trống
        if show[3] == 0:
            tinh_trang_ghe = "Hết vé"
        else:
            tinh_trang_ghe = f"{show[3]} ghế trống"
        print(f"{show[0]} | {show[2]} | {show[1]} | {tinh_trang_ghe}")
    print(f"(xếp xong sau {so_luot} lượt)")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    # Lịch gốc giữ nguyên thứ tự nhập; mỗi lần xem dùng bản sao đã xếp
    shows = make_shows()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-4): ").strip()

        if lua_chon == "1":
            # Menu phụ chọn cách xếp
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")
            cach_xep = input("Xếp theo (1-2): ").strip()
            if cach_xep == "1":
                mode = "gio"
            elif cach_xep == "2":
                mode = "ghe"
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                continue
            rows, so_luot = sort_shows(shows, mode)
            in_lich_chieu(rows, so_luot)

        elif lua_chon == "2":
            # Nhập đủ bốn thông tin rồi mới kiểm tra trong add_show
            ma_suat = input("Mã suất: ")
            ten_phim = input("Tên phim: ")
            gio_chieu = input("Giờ chiếu (HH:MM): ")
            so_ghe = input("Số ghế trống: ")
            try:
                ma_moi = add_show(shows, ma_suat, ten_phim, gio_chieu, so_ghe)
            except ValueError as loi:
                print(f"Lỗi: {loi}")
            else:
                print(f"Đã thêm suất {ma_moi}")

        elif lua_chon == "3":
            ma_suat = input("Mã suất: ")
            so_ve = input("Số vé: ")
            try:
                so_ghe_con = book(shows, ma_suat, so_ve)
            except ValueError as loi:
                print(f"Lỗi: {loi}")
            else:
                print(f"Đặt vé thành công. Còn {so_ghe_con} ghế")

        elif lua_chon == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
