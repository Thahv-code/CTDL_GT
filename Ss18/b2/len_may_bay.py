"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""
import re

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def _parse_integer(text):
    """Đổi chuỗi số nguyên (cho phép khoảng trắng hai đầu, dấu + hoặc -); sai dạng thì trả None."""
    raw = str(text).strip()
    if not re.fullmatch(r"[+-]?[0-9]+", raw):
        return None
    return int(raw)


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    # Chuẩn hóa: bỏ khoảng trắng hai đầu, viết hoa chữ ghế
    raw = str(text).strip().upper()
    # Hàng từ 1 đến 40 (không có số 0 đứng đầu), chữ ghế từ A đến F
    if not re.fullmatch(r"(?:[1-9]|[1-3][0-9]|40)[A-F]", raw):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return int(raw[:-1]), raw[-1]


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    # So sánh không phân biệt hoa thường với từng tên nhóm chuẩn
    raw = str(name).strip().lower()
    for index, group in enumerate(GROUPS):
        if raw == group.lower():
            return index
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    # Mã vé: bỏ khoảng trắng, viết hoa; phải đúng dạng VJ + 4 chữ số
    ma_ve = str(ticket).strip().upper()
    if not re.fullmatch(r"VJ[0-9]{4}", ma_ve):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    # Không cho check-in trùng mã vé (so sánh không phân biệt hoa thường)
    for passenger in passengers:
        if str(passenger[0]).strip().upper() == ma_ve:
            raise ValueError(f"Hành khách đã check-in: {ma_ve}")

    # Kiểm tra nhóm và lấy tên nhóm chuẩn theo hạng
    hang_nhom = group_rank(group)
    ten_nhom = GROUPS[hang_nhom]

    # Kiểm tra ghế và lấy ghế chuẩn dạng <hàng><chữ in hoa>
    hang_ghe, chu_ghe = parse_seat(seat)
    ma_ghe = f"{hang_ghe}{chu_ghe}"

    # Không cho trùng ghế đã có người (kể cả khác hoa thường)
    for passenger in passengers:
        if str(passenger[2]).strip().upper() == ma_ghe:
            raise ValueError(f"Ghế {ma_ghe} đã có người")

    # Chỉ thêm khi mọi dữ liệu hợp lệ
    passengers.append([ma_ve, ten_nhom, ma_ghe])
    return ma_ve


def khoa_xep(passenger):
    """Khóa xếp hành khách: (hạng nhóm tăng dần, -hàng ghế, chữ ghế tăng dần)."""
    hang_ghe, chu_ghe = parse_seat(passenger[2])
    # Hàng lớn hơn đứng trước nên lấy số âm; các tiêu chí còn lại giữ chiều tăng dần
    return group_rank(passenger[1]), -hang_ghe, chu_ghe


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    # Sao chép sâu từng hành khách để không làm thay đổi danh sách check-in gốc
    rows = [list(passenger) for passenger in passengers]

    # Insertion sort trên rows theo khóa xếp ba tiêu chí
    for i in range(1, len(rows)):
        current = rows[i]
        current_key = khoa_xep(current)
        j = i - 1
        # Dời các hành khách có khóa lớn hơn khóa hiện tại sang phải một vị trí
        while j >= 0 and khoa_xep(rows[j]) > current_key:
            rows[j + 1] = rows[j]
            j -= 1
        # Chèn hành khách hiện tại vào đúng chỗ
        rows[j + 1] = current

    return rows


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    so_khach_cho = len(passengers)
    so_khach_moi = _parse_integer(k_text)
    # k phải là số nguyên từ 1 đến số khách đang chờ
    if so_khach_moi is None or so_khach_moi < 1 or so_khach_moi > so_khach_cho:
        raise ValueError(f"Số khách phải từ 1 đến {so_khach_cho}")

    # Lấy thứ tự lên máy bay trên bản sao rồi chọn k người đầu
    thu_tu = boarding_order(passengers)
    duoc_moi = thu_tu[:so_khach_moi]
    ma_duoc_moi = [passenger[0] for passenger in duoc_moi]

    # Xóa đúng những người vừa mời khỏi danh sách chờ (sửa trực tiếp list)
    tap_ma_moi = set(ma_duoc_moi)
    passengers[:] = [passenger for passenger in passengers if passenger[0] not in tap_ma_moi]
    return ma_duoc_moi
