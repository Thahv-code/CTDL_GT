# Phân tích lỗi: đếm và tìm bài hát trong danh sách phát

## 1. Chạy tay count() trên danh sách bốn bài

Mã cũ dùng `while current.next is not None`, bắt đầu với `current = head` (ZM001), `total = 0`.

| Vòng lặp | current trước vòng | total sau vòng | current sau vòng |
|---|---|---|---|
| 1 | ZM001 | 1 | ZM002 |
| 2 | ZM002 | 2 | ZM003 |
| 3 | ZM003 | 3 | ZM004 |

Sau vòng 3, `current` ở ZM004 và `ZM004.next` là `None` nên vòng lặp dừng. Node ZM004 (node cuối) **chưa được đếm**, nên kết quả là 3 thay vì 4.

## 2. Điều kiện đúng của vòng while trong count

Điều kiện phải là `while current is not None:`. Khi đó vòng lặp xử lý cả node cuối (lúc `current` là ZM004, đếm xong rồi `current = current.next` thành `None` thì dừng).

## 3. Vì sao empty.count() báo AttributeError? Sau khi sửa còn lỗi không?

Danh sách mới tạo có `head` là `None`, nên `current = self.head` là `None`. Điều kiện cũ `current.next` truy cập thuộc tính `next` của `None` nên báo `AttributeError: 'NoneType' object has no attribute 'next'`. Sau khi đổi thành `current is not None` thì điều kiện sai ngay từ đầu, vòng lặp không chạy, hàm trả về 0. Không còn lỗi.

## 4. Trong find, biến nào bị dời đi? Sau find("ZM003"), head trỏ tới node nào?

Biến bị dời là chính `self.head` (lệnh `self.head = self.head.next`). Sau `find("ZM003")`, `head` trỏ tới node ZM003, vì vòng lặp dời `head` qua ZM001, ZM002 rồi dừng khi gặp ZM003.

## 5. Các node ZM001, ZM002 còn trong bộ nhớ không? Còn đi tới được không?

Không còn đi tới được: `head` đã rời đi, `tail` chỉ trỏ ZM004 và không có node nào trỏ tới ZM001, ZM002 (node đứng trước trỏ tới node sau, không có chiều ngược lại). Không còn tham chiếu nào tới chúng nên Python thu hồi bộ nhớ của hai node này. Vì vậy `to_text()` chỉ còn `ZM003 -> ZM004 -> None`, và danh sách mất bài vĩnh viễn.

## 6. Vì sao find("ZM999") trả về 2? Khi không tìm thấy phải trả về gì?

Lúc đó `head` đang là ZM003 (do lần tìm trước), danh sách thực tế chỉ còn 2 node. Tìm ZM999 không thấy, vòng lặp dời `head` qua 2 node (`position` tăng lên 2) đến khi `head` là `None`, rồi mã cũ `return position` nên ra 2. Khi không tìm thấy phải trả về `None`.

## 7. Vòng lặp của find viết lại với biến current

```python
def find(self, code):
    position = 0
    current = self.head
    while current is not None:
        if current.value == code:
            return position
        current = current.next
        position += 1
    return None
```

`head` không bị đụng tới nên danh sách giữ nguyên sau mỗi lần tìm.

## 8. Big-O thời gian của count và find, kèm lý do

- `count`: O(n). Phải đi qua đủ n node, mỗi node một lần, vì danh sách liên kết không lưu sẵn số node và chỉ đi tới node sau bằng `next`.
- `find`: O(n) trong trường hợp xấu nhất (bài ở cuối hoặc không có: duyệt hết n node); trường hợp tốt nhất O(1) khi bài ở đầu. Không truy cập thẳng theo vị trí được như list Python.