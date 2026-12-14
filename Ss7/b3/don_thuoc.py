def make_orders():
    """Trả về danh sách 9 đơn thuốc mẫu trong ngày."""
    return [
        ["PC1001", "MOI", 120000],
        ["PC1002", "HUY", 85000],
        ["PC1003", "MOI", 210000],
        ["PC1003", "MOI", 210000],
        ["PC1004", "HUY", 50000],
        ["PC1005", "MOI", 340000],
        ["PC1005", "MOI", 340000],
        ["PC1005", "MOI", 340000],
        ["PC1006", "MOI", 95000],
    ]


def is_valid_order_code(code):
    """Kiểm tra mã đơn hợp lệ dạng PC + 4 chữ số (không phân biệt hoa thường)."""
    if not isinstance(code, str):
        return False
    cleaned = code.strip().upper()
    return len(cleaned) == 6 and cleaned.startswith("PC") and cleaned[2:].isdigit()


def add_order(orders, code, amount):
    """Thêm đơn mới vào cuối danh sách. Trả về True nếu thành công, False nếu sai dữ liệu."""
    if not is_valid_order_code(code):
        return False
    if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
        return False
    orders.append([code.strip().upper(), "MOI", amount])
    return True


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã `code` đang 'MOI' sang 'HUY'. Trả về số đơn đã hủy."""
    if not is_valid_order_code(code):
        return 0
    target_code = code.strip().upper()
    cancelled_count = 0
    for order in orders:
        if order[0] == target_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1
    return cancelled_count


def compact(orders):
    """Dồn các đơn 'MOI' lên đầu danh sách tại chỗ trong một lượt, giữ nguyên thứ tự.

    Trả về tuple (so_don_moi, so_lan_gan).
    """
    write_idx = 0
    assign_count = 0
    for read_idx in range(len(orders)):
        if orders[read_idx][1] == "MOI":
            orders[write_idx] = orders[read_idx]
            write_idx += 1
            assign_count += 1
    return write_idx, assign_count


def drop_cancelled(orders):
    """Bỏ toàn bộ đơn 'HUY' tại chỗ trong một lượt. Trả về số đơn đã bỏ."""
    original_len = len(orders)
    valid_count, _ = compact(orders)
    del orders[valid_count:]
    return original_len - valid_count


def merge_duplicates(orders):
    """Gộp các đơn trùng mã liền nhau tại chỗ trong một lượt, giữ đơn đầu mỗi nhóm.

    Trả về số đơn trùng đã gộp.
    """
    original_len = len(orders)
    if original_len <= 1:
        return 0

    write_idx = 1
    for read_idx in range(1, original_len):
        # Chỉ giữ lại đơn hiện tại nếu mã đơn khác với đơn đứng ngay trước nó
        if orders[read_idx][0] != orders[write_idx - 1][0]:
            orders[write_idx] = orders[read_idx]
            write_idx += 1

    del orders[write_idx:]
    return original_len - write_idx


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đối xứng."""
    left = 0
    right = len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
