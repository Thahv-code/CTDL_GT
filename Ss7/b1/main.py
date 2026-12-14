"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần"."""
    for index, drug in enumerate(shelf.items(), 1):
        print(f"{index}. {drug[0]} | {drug[1]} | {drug[2]} hộp")
    print(f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần")


def receive_menu(shelf):
    """Chức năng 2: hỏi mã, tên, số hộp; mã đã có thì cộng dồn, mã mới thì thêm vào cuối."""
    code = input("Mã thuốc: ")
    name = input("Tên thuốc: ")
    qty_text = input("Số hộp: ")
    try:
        action, drug = receive(shelf, code, name, qty_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    if action == "cộng":
        print(f"Đã cộng thêm {drug[0]}: còn {drug[2]} hộp.")
    else:
        print(f"Đã thêm mới {drug[0]}: còn {drug[2]} hộp.")


def find_menu(shelf):
    """Chức năng 3: hỏi mã, in vị trí (tính từ 1) hoặc thông báo không có, kèm số mã đã so sánh."""
    code = input("Mã thuốc: ")
    before = shelf.checks
    index = shelf.find(code)
    compared = shelf.checks - before
    if index is None:
        print(f"Không có thuốc này (so sánh {compared} mã).")
        return
    drug = shelf.get(index)
    print(f"Vị trí {index + 1}: {drug[1]}, còn {drug[2]} hộp (so sánh {compared} mã).")


def sell_menu(shelf):
    """Chức năng 4: hỏi mã và số hộp bán, in số hộp còn lại hoặc "Lỗi: <thông báo>"."""
    code = input("Mã thuốc: ")
    qty_text = input("Số hộp bán: ")
    try:
        drug = sell(shelf, code, qty_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã bán {qty_text.strip()} hộp {drug[0]}: còn {drug[2]} hộp.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shelf = make_shelf()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_shelf(shelf)
        elif choice == "2":
            receive_menu(shelf)
        elif choice == "3":
            find_menu(shelf)
        elif choice == "4":
            sell_menu(shelf)
        elif choice == "5":
            print("Đã đóng quầy. Chúc sức khỏe!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()