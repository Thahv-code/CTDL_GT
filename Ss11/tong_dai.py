import re


class Node:
    """Một mắt xích (cuộc gọi) trong hàng đợi liên kết."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi liên kết (FIFO) không duyệt, không dùng list Python."""

    def __init__(self):
        self.head = None   # Đầu hàng (cuộc gọi chờ lâu nhất)
        self.tail = None   # Cuối hàng (cuộc gọi vừa đến)
        self._size = 0     # Số lượng cuộc gọi hiện đang chờ

    def enqueue(self, item):
        """Thêm một phần tử vào cuối hàng đợi — O(1)."""
        node = Node(item)
        if self.tail is None:
            # Hàng đợi đang rỗng: node mới vừa là head vừa là tail
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def dequeue(self):
        """Lấy và xóa phần tử ở đầu hàng đợi — O(1)."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        item = self.head.value
        self.head = self.head.next
        if self.head is None:
            # Bẫy 1: đã lấy hết phần tử cuối cùng -> đưa tail về None
            self.tail = None
        self._size -= 1
        return item

    def peek(self):
        """Xem phần tử ở đầu hàng đợi mà không lấy ra — O(1)."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def is_empty(self):
        """Kiểm tra hàng đợi có rỗng không — O(1)."""
        return self._size == 0

    def size(self):
        """Trả về số phần tử hiện có trong hàng đợi — O(1)."""
        return self._size


def waiting(queue):
    """Có sẵn: trả về danh sách các cuộc gọi đang chờ theo thứ tự từ đầu đến cuối."""
    items = []
    current = queue.head
    while current is not None:
        items.append(current.value)
        current = current.next
    return items


def is_valid_phone(phone):
    """Kiểm tra số điện thoại: đúng 10 chữ số và bắt đầu bằng số 0."""
    return bool(re.fullmatch(r"0\d{9}", phone))


def is_phone_waiting(queue, phone):
    """Kiểm tra số điện thoại đã có trong hàng chờ hiện tại chưa."""
    for _, existing_phone in waiting(queue):
        if existing_phone == phone:
            return True
    return False


def make_queue():
    """Có sẵn: tạo hàng chờ mẫu gồm 3 cuộc gọi CG001, CG002, CG003."""
    q = LinkedQueue()
    q.enqueue(("CG001", "0901234567"))
    q.enqueue(("CG002", "0912000111"))
    q.enqueue(("CG003", "0388765432"))
    return q
