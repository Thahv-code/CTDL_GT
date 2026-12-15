# Phân tích lỗi: Mục "Nghe gần đây" (Danh sách liên kết đôi)

## 1. Giá trị `prev` của `ZM004` và `ZM002` sau bốn lệnh `add_last`
- `prev` của node `ZM004` đang là **`None`**.
- `prev` của node `ZM002` cũng đang là **`None`**.
- *(Tất cả các node khi khởi tạo đều có `self.prev = None`, và hàm `add_last` hiện tại không hề cập nhật thuộc tính này).*

## 2. Vì sao duyệt xuôi vẫn đủ bốn bài, còn duyệt ngược chỉ được một bài?
- **Duyệt xuôi (`to_text`):** Đi từ `head` (`ZM001`) theo con trỏ `next`. Vì `add_last` đã nối đúng `self.tail.next = node` nên chuỗi liên kết xuôi `ZM001 -> ZM002 -> ZM003 -> ZM004 -> None` hoàn toàn đầy đủ.
- **Duyệt ngược (`to_text_backward`):** Bắt đầu từ `tail` (`ZM004`) và đi lùi theo `current.prev`. Do `ZM004.prev` là `None`, vòng lặp `while current is not None:` dừng ngay sau bước đầu tiên nên chỉ in ra đúng một bài `ZM004 -> None`.

## 3. Lệnh cần thêm trong `add_last` và thứ tự đặt lệnh
- **Lệnh cần thêm:** `node.prev = self.tail`
- **Vị trí:** Đặt trong nhánh **`else:`** (khi danh sách đã có ít nhất một node).
- **Thứ tự:** Phải đứng **trước** dòng `self.tail = node`. Vì trước khi cập nhật `self.tail` sang `node` mới, `self.tail` vẫn đang trỏ tới node cuối cũ — chính là node đứng liền trước `node` mới. Nếu đặt sau thì `self.tail` đã là chính `node` mới, khiến `node.prev` tự trỏ vào chính nó (`node.prev = node`) tạo vòng lặp vô hạn.

## 4. Kết quả dòng "Bài đứng trước bài cũ nhất" sau khi sửa `add_last`
- Khi sửa xong `add_last` mà chưa sửa `remove_first`, dòng `"Bài đứng trước bài cũ nhất:"` sẽ in ra địa chỉ đối tượng node `ZM001` (dạng `<__main__.Node object at 0x...>`).
- **Lý do:** Lúc này `ZM002.prev` đã trỏ về `ZM001`. Khi `remove_first()` dời `self.head` sang `ZM002` nhưng quên xóa liên kết ngược `self.head.prev = None`, node `ZM002` (lúc này là `head` mới) vẫn giữ tham chiếu `prev` trỏ về node `ZM001` đã bị gỡ.

## 5. Lệnh cần thêm trong `remove_first` để cắt liên kết về node đã bỏ
Sau khi dời `self.head = self.head.next`, nếu danh sách vẫn còn phần tử (`self.head is not None`), cần thêm lệnh:

    self.head.prev = None

## 6. Trạng thái của `head` và `tail` khi xóa node duy nhất & cách sửa
- **Hiện tại:** Khi danh sách chỉ có 1 bài (`ZM010`), `self.head` và `self.tail` cùng trỏ tới node đó. Gọi `remove_first()` làm `self.head = self.head.next` thành `None`, nhưng `self.tail` **không được cập nhật**
