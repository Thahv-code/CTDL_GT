import re


class Node:
    """Đại diện cho một mắt xích (khách hàng) trong danh sách liên kết đơn."""

    def __init__(self, value, next=None):
        self.value = value  # Mã khách hàng (ví dụ: "KH101")
        self.next = next    # Con trỏ trỏ tới khách hàng tiếp theo (mặc định là None)


class PreorderList:
    """Quản lý danh sách khách đặt cọc bằng danh sách liên kết đơn."""

    def __init__(self):
        self.head = None  # Khách đặt cọc sớm nhất (đầu danh sách)
        self.tail = None  # Khách đặt cọc muộn nhất (cuối danh sách)
        self.size = 0     # Tổng số khách hiện có trong danh sách

    def is_empty(self):
        """Kiểm tra danh sách có đang rỗng hay không."""
        return self.size == 0

    def contains(self, code):
        """Kiểm tra mã khách đã tồn tại trong danh sách chưa (tránh trùng lặp)."""
        current = self.head  # Bắt đầu duyệt từ đầu danh sách
        while current is not None:
            if current.value == code:
                return True  # Tìm thấy mã trùng khớp
            current = current.next  # Di chuyển sang node kế tiếp
        return False  # Duyệt hết danh sách nhưng không thấy

    def get(self, pos):
        """Lấy mã khách tại vị trí pos (vị trí đếm từ 1)."""
        # Kiểm tra vị trí nằm ngoài phạm vi hợp lệ [1, size]
        if pos < 1 or pos > self.size:
            raise IndexError("Vị trí không hợp lệ")

        current = self.head
        # Nhảy (pos - 1) bước để đến đúng node tại vị trí pos
        for _ in range(pos - 1):
            current = current.next
        return current.value

    def insert_at(self, pos, code):
        """Chèn khách mới vào vị trí pos (1 <= pos <= size + 1)."""
        # Vị trí chèn hợp lệ từ đầu (1) đến ngay sau người cuối (size + 1)
        if pos < 1 or pos > self.size + 1:
            raise IndexError("Vị trí chèn không hợp lệ")

        new_node = Node(code)  # Tạo node mới chứa mã khách

        # Trường hợp 1: Chèn vào đầu danh sách (vị trí 1)
        if pos == 1:
            new_node.next = self.head  # Nối đuôi node mới vào đầu cũ
            self.head = new_node       # Cập nhật head trỏ về node mới
            if self.tail is None:      # Bẫy: danh sách ban đầu rỗng
                self.tail = new_node   # Node mới vừa là đầu vừa là cuối

        # Trường hợp 2: Chèn vào cuối danh sách (vị trí size + 1)
        elif pos == self.size + 1:
            self.tail.next = new_node  # Nối người cuối hiện tại tới node mới
            self.tail = new_node       # Dời tail sang node mới (O(1))

        # Trường hợp 3: Chèn vào vị trí giữa (1 < pos <= size)
        else:
            prev = self.head
            # Đi (pos - 2) bước để dừng ở node đứng ngay trước vị trí chèn (pos - 1)
            for _ in range(pos - 2):
                prev = prev.next
            new_node.next = prev.next  # Nối node mới vào người phía sau trước
            prev.next = new_node       # Nối người phía trước vào node mới

        self.size += 1  # Tăng tổng số khách lên 1

    def add_last(self, code):
        """Thêm khách đặt cọc mới vào cuối danh sách."""
        # Tái sử dụng hàm insert_at tại vị trí cuối cùng (size + 1)
        self.insert_at(self.size + 1, code)

    def remove_at(self, pos):
        """Hủy suất tại vị trí pos (1 <= pos <= size) và trả về mã khách bị hủy."""
        if self.is_empty():
            raise IndexError("Danh sách đang trống")
        if pos < 1 or pos > self.size:
            raise IndexError("Vị trí hủy không hợp lệ")

        # Trường hợp 1: Hủy suất ở đầu danh sách (vị trí 1)
        if pos == 1:
            removed_code = self.head.value  # Lưu lại mã khách trước khi xóa
            self.head = self.head.next      # Đẩy head sang người kế tiếp
            if self.head is None:           # Bẫy: danh sách chỉ có 1 người và vừa bị xóa
                self.tail = None            # Đưa tail về None để tránh trỏ vào node "ma"

        # Trường hợp 2: Hủy suất ở giữa hoặc cuối danh sách
        else:
            prev = self.head
            # Đi (pos - 2) bước để dừng ở node đứng ngay trước node cần xóa
            for _ in range(pos - 2):
                prev = prev.next
            target = prev.next              # Node bị hủy nằm ngay sau prev
            removed_code = target.value     # Lưu lại mã khách bị hủy
            prev.next = target.next         # Bắc cầu bỏ qua node target

            # Bẫy: nếu xóa đúng người cuối cùng, cập nhật lại tail về prev
            if pos == self.size:
                self.tail = prev

        self.size -= 1  # Giảm tổng số khách đi 1
        return removed_code

    def page(self, start_pos, page_size=3):
        """Lấy một trang tối đa page_size khách bắt đầu từ start_pos (đếm từ 1)."""
        if start_pos < 1 or start_pos > self.size:
            raise IndexError("Vị trí trang không hợp lệ")

        current = self.head
        # Di chuyển tới node bắt đầu của trang
        for _ in range(start_pos - 1):
            current = current.next

        result = []
        current_pos = start_pos
        count = 0
        # Lấy tối đa page_size khách; tự dừng nếu chạm cuối danh sách (current is None)
        while current is not None and count < page_size:
            result.append((current_pos, current.value))
            current = current.next
            current_pos += 1
            count += 1
        return result

    def to_text(self):
        """Chuyển toàn bộ danh sách thành chuỗi dạng: KH101 -> KH102 -> None."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


def is_valid_code(code):
    """Kiểm tra định dạng mã khách: bắt đầu bằng 'KH' và theo sau là đúng 3 chữ số."""
    return bool(re.fullmatch(r"KH\d{3}", code))


def make_list():
    """Tạo danh sách mẫu ban đầu gồm 5 khách từ KH101 đến KH105."""
    ds = PreorderList()
    for code in ["KH101", "KH102", "KH103", "KH104", "KH105"]:
        ds.add_last(code)
    return ds
