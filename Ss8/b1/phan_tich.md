# Phân tích lỗi: nút "Bài trước" và "Bài tiếp theo"

## 1. current ở đâu sau play_first() và next_song()? prev_song() hiện tại dời theo liên kết nào?
- Sau `play_first()`: `current` trỏ tới node đầu tiên (`head`, tức bài `ZM001`).
- Sau `next_song()`: `current` dịch chuyển sang phải một node (tới bài `ZM002`).
- Trong mã lỗi hiện tại, `prev_song()` đang dời theo liên kết **`next`** (`self.current = self.current.next`) thay vì liên kết **`prev`**, khiến nút "Bài trước" lại nhảy tới bài phía sau.

## 2. Dòng lệnh cần sửa trong prev_song
Đổi dòng dịch chuyển con trỏ từ `self.current = self.current.next` thành:

    self.current = self.current.prev

## 3. Lần bấm "Bài trước" thứ hai: current thành gì? Vì sao AttributeError?
- Ở lần bấm "Bài trước" thứ nhất (tại `ZM002`), do đi nhầm theo `next` nên `current` nhảy tới bài cuối (`ZM003`).
- Ở lần bấm "Bài trước" thứ hai (tại `ZM003`), lệnh `self.current = self.current.next` gán `current` thành **`None`** (vì `ZM003.next` là `None`).
- Ngay sau đó, hàm truy cập thuộc tính `self.current.value` trên giá trị `None` nên Python báo lỗi **`AttributeError: 'NoneType' object has no attribute 'value'`**.

## 4. Vì sao phải kiểm tra biên trước khi dời current?
Nếu đang ở bài cuối (`current.next is None`) mà vẫn dời sang `next`, hoặc đang ở bài đầu (`current.prev is None`) mà vẫn dời sang `prev`, thì `current` sẽ bị gán thành `None`. Điều này vừa làm mất vị trí bài đang phát hiện tại, vừa gây sập chương trình (`AttributeError`) ở các thao tác tiếp theo.

## 5. Điều kiện "đang ở bài cuối", "đang ở bài đầu" chỉ dùng current
- **Đang ở bài cuối:** `self.current.next is None`
- **Đang ở bài đầu:** `self.current.prev is None`

## 6. Trình phát mới mở: current là gì? next_song() báo lỗi gì?
- Khi trình phát mới mở (chưa bấm `play_first()`), `self.current` có giá trị là **`None`**.
- Nếu bấm `next_song()` ngay lúc này, chương trình truy cập `self.current.next` trên `None` và ném ra ngoại lệ **`AttributeError: 'NoneType' object has no attribute 'next'`**.

## 7. play_first() khi danh sách chưa có bài: hiện tại làm gì, sửa thế nào?
- **Hiện tại:** `self.current = self.head` gán `current` bằng `None`, sau đó truy cập thuộc tính của `self.current` để trả về thông báo phát bài gây ra lỗi **`AttributeError`**.
- **Cách sửa:** Kiểm tra `if self.head is None:` ở đầu hàm `play_first()`. Nếu danh sách rỗng thì giữ `self.current = None` và trả về thông báo danh sách trống ngay lập tức.

## 8. Số bước mỗi lần bấm nút; nếu là danh sách liên kết đơn thì nút "Bài trước" tốn bao nhiêu?
- **Với danh sách liên kết đôi:** Cả "Bài tiếp theo" và "Bài trước" đều chỉ tốn **1 bước** — độ phức tạp $O(1)$, vì mỗi node lưu sẵn con trỏ `next` và `prev`.
- **Nếu dùng danh sách liên kết đơn:** Nút "Bài trước" không có con trỏ ngược nên phải duyệt lại từ `head` đến ngay trước `current`, tốn tối đa $n - 1$ bước (với $n$ là số bài) — độ phức tạp $O(n)$.

## Bảng trạng thái

| Thao tác | current trước | current sau | Thông báo trả về |
|---|---|---|---|
| play_first() | None | ZM001 | Đang phát: ZM001 |
| next_song() | ZM001 | ZM002 | Đang phát: ZM002 |
| prev_song() | ZM002 | ZM001 | Đang phát: ZM001 |
| prev_song() | ZM001 | ZM001 | Đang ở bài đầu danh sách |
| next_song() ở ZM003 | ZM003 | ZM003 | Đang ở bài cuối danh sách |
