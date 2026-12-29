"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""
import re


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def _parse_integer(text):
    """Đổi chuỗi số nguyên (cho phép khoảng trắng hai đầu, dấu + hoặc -); sai dạng thì trả None."""
    raw = str(text).strip()
    if not re.fullmatch(r"[+-]?[0-9]+", raw):
        return None
    return int(raw)


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    # Giờ phải gồm đúng 2 chữ số, dấu hai chấm, 2 chữ số (không chấp nhận 9:15 hay 09-15)
    time_text = str(text).strip()
    if not re.fullmatch(r"[0-9]{2}:[0-9]{2}", time_text):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour = int(time_text[:2])
    minute = int(time_text[3:])
    # Chỉ nhận từ 08:00 đến 23:59
    if hour < 8 or hour > 23 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    # Chuẩn hóa mã cần tìm: bỏ khoảng trắng hai đầu, viết hoa
    ma_suat = str(code).strip().upper()
    for show in shows:
        if str(show[0]).strip().upper() == ma_suat:
            return show
    raise ValueError(f"Không có suất {ma_suat}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    # Mã suất: bỏ khoảng trắng, viết hoa; không được rỗng và không trùng mã đã có
    ma_suat = str(code).strip().upper()
    if ma_suat == "":
        raise ValueError(f"Mã suất trống hoặc đã có: {ma_suat}")
    for show in shows:
        if str(show[0]).strip().upper() == ma_suat:
            raise ValueError(f"Mã suất trống hoặc đã có: {ma_suat}")

    # Tên phim: bỏ khoảng trắng hai đầu, không được rỗng
    ten_phim = str(film).strip()
    if ten_phim == "":
        raise ValueError("Tên phim không được để trống")

    # Giờ chiếu: kiểm tra bằng check_time, nhận lại chuỗi đã chuẩn hóa
    gio_chieu = check_time(time_text)

    # Số ghế trống: số nguyên từ 0 đến 200
    so_ghe = _parse_integer(seats_text)
    if so_ghe is None or so_ghe < 0 or so_ghe > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    # Chỉ thêm vào danh sách khi mọi dữ liệu đều hợp lệ
    shows.append([ma_suat, ten_phim, gio_chieu, so_ghe])
    return ma_suat


def truoc_theo_gio(a, b):
    """True nếu suất a đứng trước suất b khi xếp theo giờ chiếu tăng dần."""
    # Giờ HH:MM có đúng 2 chữ số nên so chuỗi cũng đúng thứ tự thời gian; cùng giờ thì theo mã
    return (a[2], str(a[0]).strip().upper()) < (b[2], str(b[0]).strip().upper())


def truoc_theo_ghe(a, b):
    """True nếu suất a đứng trước suất b khi xếp theo ghế trống giảm dần."""
    # Nhiều ghế trống hơn đứng trước; cùng số ghế thì mã nhỏ hơn đứng trước
    if a[3] != b[3]:
        return a[3] > b[3]
    return str(a[0]).strip().upper() < str(b[0]).strip().upper()


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    # Chọn hàm so sánh "a đứng trước b" theo cách xếp
    if mode == "gio":
        dung_truoc = truoc_theo_gio
    elif mode == "ghe":
        dung_truoc = truoc_theo_ghe
    else:
        raise ValueError("Cách xếp không hợp lệ")

    # Sao chép sâu từng dòng để không làm thay đổi lịch gốc
    rows = [list(show) for show in shows]
    n = len(rows)
    if n < 2:
        return rows, 0

    so_luot = 0
    # Bubble sort có cờ dừng sớm: mỗi lượt đẩy phần tử lớn nhất về cuối đoạn chưa xếp
    for i in range(n - 1):
        co_doi = False
        for j in range(n - 1 - i):
            # Nếu suất đứng sau phải đứng trước suất đứng trước thì đổi chỗ
            if dung_truoc(rows[j + 1], rows[j]):
                rows[j], rows[j + 1] = rows[j + 1], rows[j]
                co_doi = True
        so_luot += 1
        # Hết một lượt mà không có lần đổi chỗ nào thì danh sách đã xếp xong
        if not co_doi:
            break
    return rows, so_luot


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    # Tìm suất trước; mã không có thì find_show báo lỗi
    show = find_show(shows, code)

    # Số vé phải là số nguyên từ 1 đến 10
    so_ve = _parse_integer(qty_text)
    if so_ve is None or so_ve < 1 or so_ve > 10:
        raise ValueError("Số vé phải từ 1 đến 10")

    # Không đủ ghế thì báo lỗi, không thay đổi số ghế
    if so_ve > show[3]:
        raise ValueError(f"Suất {str(show[0]).strip().upper()} chỉ còn {show[3]} ghế")

    # Trừ ghế sau khi mọi kiểm tra đã hợp lệ
    show[3] -= so_ve
    return show[3]
