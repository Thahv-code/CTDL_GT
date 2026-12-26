"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""
import re

PHONE_ERROR = "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
ITEM_PATTERN = re.compile(r"^([A-Za-z0-9]{2,8})\s+[xX]\s*([1-9]|10)$")


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def normalize_phone(phone_text):
    """Bỏ khoảng trắng và kiểm tra số điện thoại 10 chữ số bắt đầu bằng 0."""
    phone = "".join(str(phone_text).split())
    if re.fullmatch(r"0[0-9]{9}", phone) is None:
        raise ValueError(PHONE_ERROR)
    return phone


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    items = []  # danh sách (mã thuốc, số lượng) theo thứ tự nhập
    seen = set()  # các mã thuốc đã gặp trong đơn, đã viết hoa
    for part in str(text).split(","):
        raw = part.strip()
        match = ITEM_PATTERN.fullmatch(raw)
        if match is None:
            raise ValueError(f"Dòng thuốc sai dạng: {raw}")
        code = match.group(1).upper()
        quantity = int(match.group(2))
        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")
        seen.add(code)
        items.append((code, quantity))
    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    # Kiểm tra hết dữ liệu trước khi lấy mã để đơn lỗi không làm mã nhảy.
    phone = normalize_phone(phone_text)
    items = parse_items(items_text)
    order_code = f"DT{book['next']:04d}"
    book["orders"][order_code] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_code)
    book["next"] += 1
    return order_code


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = normalize_phone(phone_text)
    codes = book["by_phone"].get(phone)
    if not codes:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(codes)


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    codes = orders_of(book, phone_text)
    totals = {}  # mã thuốc -> tổng số lượng, giữ thứ tự xuất hiện lần đầu
    for order_code in codes:
        for code, quantity in book["orders"][order_code]["items"]:
            totals[code] = totals.get(code, 0) + quantity
    best_code = None
    best_quantity = 0
    for code, quantity in totals.items():
        if quantity > best_quantity:  # chỉ đổi khi lớn hơn hẳn để giữ thuốc xuất hiện trước
            best_code = code
            best_quantity = quantity
    return best_code, best_quantity


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_code = str(order_text).strip().upper()
    if order_code not in book["orders"]:
        raise ValueError(f"Không có đơn {order_code}")
    order = book["orders"].pop(order_code)
    phone = order["phone"]
    codes = book["by_phone"].get(phone, [])
    if order_code in codes:
        codes.remove(order_code)
    if not codes:
        book["by_phone"].pop(phone, None)
    return phone
