"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def seat_menu(hall, action, done_text):
    """Chức năng 2 và 3: hỏi tên ghế, gọi action (book hoặc cancel), in "<done_text> <ghế>." hoặc "Lỗi: <thông báo>"."""
    text = input("Ghế (ví dụ C5): ")
    try:
        name = action(hall, text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"{done_text} {name}.")


def block_menu(hall):
    """Chức năng 4: hỏi số người (1-10), in gợi ý khối ghế liền nhau hoặc thông báo không đủ."""
    text = input("Số người: ").strip()
    if not text.isdecimal() or not 1 <= int(text) <= 10:
        print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
        return
    block = find_block(hall, int(text))
    if block is None:
        print("Không còn đủ ghế liền nhau.")
    else:
        print(f"Gợi ý: {block[0]} đến {block[1]}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            print(render(hall))
            free, total = free_count(hall)
            print(f"Còn trống {free}/{total} ghế")
        elif choice == "2":
            seat_menu(hall, book, "Đã đặt ghế")
        elif choice == "3":
            seat_menu(hall, cancel, "Đã hủy ghế")
        elif choice == "4":
            block_menu(hall)
        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()