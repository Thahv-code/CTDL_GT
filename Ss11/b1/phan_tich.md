# Phân tích và thiết kế: Tổng đài Mobifone 9090 (Hàng đợi liên kết)

## 1. Input / Output từng chức năng

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem hàng chờ** | - Lựa chọn menu chính: `"1"` | - In từng dòng dạng `<vị trí>. <mã> \| <sđt>`<br>- Dòng cuối: `Đang chờ: <n> cuộc gọi` | - Hàng chờ rỗng: In `Đang chờ: 0 cuộc gọi` (hoặc thông báo hàng trống nếu có). |
| **2. Có cuộc gọi đến** | - `số điện thoại`: chuỗi 10 chữ số, bắt đầu bằng `0`. | - Xếp vào cuối hàng chờ, in: `Đã xếp <MÃ> (<SĐT>), vị trí <n>.` | - Số thiếu/thừa chữ số, không bắt đầu bằng `0`, có chữ: Báo lỗi số điện thoại không hợp lệ.<br>- Số đang chờ gọi lại: Báo lỗi số này đang có trong hàng chờ.<br>- Số đã nghe xong gọi lại: Xếp bình thường với **mã `CGxxx` mới** (không dùng lại mã cũ). |
| **3. Nhận cuộc gọi** | - Lựa chọn menu chính: `"3"` | - Lấy cuộc gọi ở đầu hàng chờ (`dequeue`), in: `Đang nghe <MÃ> (<SĐT>).` | - Hàng chờ trống: Bắt `IndexError("hàng đợi rỗng")`, in thông báo hàng chờ trống, chương trình không dừng. |
| **4. Xem cuộc gọi tiếp theo** | - Lựa chọn menu chính: `"4"` | - Gọi `peek()` (không lấy ra), in: `Tiếp theo: <MÃ> (<SĐT>)`. Xem 2 lần vẫn cùng 1 cuộc gọi, `size` không đổi. | - Hàng chờ trống: Báo không có cuộc gọi nào đang chờ. |
| **5. Thoát** | - Lựa chọn menu chính: `"5"` | - In lời chào và kết thúc vòng lặp chương trình. | - Nhập menu chính khác `1`–`5`: Báo `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình (Mã giả)

    Khởi tạo hang_cho = make_queue() (gồm CG001, CG002, CG003; bộ đếm mã next_id = 4)
    Lặp vô hạn:
        In menu chính (1-5)
        Đọc lựa chọn:
        - Nếu "1":
            In danh sách waiting(hang_cho) kèm số thứ tự từ 1
            In "Đang chờ: <size> cuộc gọi"
        - Nếu "2":
            Đọc số điện thoại (strip)
            Nếu sai định dạng (không phải 10 số, không bắt đầu bằng '0'): báo lỗi, quay lại menu
            Nếu số điện thoại đang nằm trong hàng chờ: báo lỗi, quay lại menu
            Tạo mã mới CG{next_id:03d}, tăng next_id += 1
            Gọi hang_cho.enqueue((ma, sdt))
            In "Đã xếp <MÃ> (<SĐT>), vị trí <size>."
        - Nếu "3":
            Nếu hang_cho.is_empty(): báo "Hàng chờ đang trống."
            Ngược lại: gọi (ma, sdt) = hang_cho.dequeue()
                      In "Đang nghe <MÃ> (<SĐT>)."
        - Nếu "4":
            Nếu hang_cho.is_empty(): báo "Hàng chờ đang trống."
            Ngược lại: gọi (ma, sdt) = hang_cho.peek()
                      In "Tiếp theo: <MÃ> (<SĐT>)"
        - Nếu "5":
            In lời chào và thoát vòng lặp
        - Khác:
            Báo "Lựa chọn không hợp lệ."

## 3. Sơ đồ `head`, `tail` sau từng thao tác (nhận hết rồi có cuộc gọi mới)

**Trạng thái ban đầu (3 cuộc gọi):**

    head                                      tail
     |                                         |
    [CG001] -> [CG002] -> [CG003] -> None    (_size = 3)

**Sau khi `dequeue()` lần 1 (nhận CG001):**

    head                    tail
     |                       |
    [CG002] -> [CG003] -> None               (_size = 2)

**Sau khi `dequeue()` lần 2 (nhận CG002):**

    head (và tail)
     |
    [CG003] -> None                          (_size = 1)

**Sau khi `dequeue()` lần 3 (nhận CG003 — bẫy nhận hết):**
- `head` được dời sang `head.next` (tức `None`).
- Vì `head is None`, bắt buộc phải gán luôn **`tail = None`**.

    head = None, tail = None                 (_size = 0)

**Sau khi `enqueue(CG004)` (có cuộc gọi mới sau khi đã rỗng):**
- Vì `tail is None` (hàng đợi đang rỗng), node mới `CG004` trở thành **cả `head` lẫn `tail`**.

    head (và tail)
     |
    [CG004] -> None                          (_size = 1)

## 4. Vì sao cần cả `head` và `tail`? Big-O & So sánh với `list.pop(0)`

- **Vì sao hàng đợi cần cả `head` và `tail`?**
  - Hàng đợi hoạt động theo nguyên tắc FIFO (vào sau ở cuối, ra trước ở đầu).
  - `head` giúp **lấy ra (`dequeue`)** và **xem trước (`peek`)** ở đầu hàng ngay lập tức trong $O(1)$.
  - `tail` giúp **thêm vào (`enqueue`)** ở cuối hàng ngay lập tức trong $O(1)$ mà không phải duyệt từ `head` đi qua toàn bộ danh sách để tìm node cuối.

- **Bảng độ phức tạp thời gian (Big-O):**

| Phương thức | Độ phức tạp | Giải thích |
|---|---|---|
| `enqueue(item)` | $O(1)$ | Chỉ nối `tail.next = node` và cập nhật `tail = node` (không duyệt). |
| `dequeue()` | $O(1)$ | Chỉ lấy `head.value` và dời `head = head.next` (nếu rỗng thì `tail = None`). |
| `peek()` | $O(1)$ | Trả về trực tiếp `head.value` mà không thay đổi liên kết. |
| `is_empty()` | $O(1)$ | Kiểm tra `self._size == 0`. |
| `size()` | $O(1)$ | Trả về trực tiếp biến đếm `self._size`. |

- **Vì sao `list.pop(0)` không phù hợp khi hàng chờ dài?**
  - Trong Python, `list` là mảng động lưu các phần tử liền kề nhau trong bộ nhớ. Mỗi lần gọi `pop(0)` để xóa cuộc gọi đầu hàng, Python phải **dịch chuyển toàn bộ $n - 1$ cuộc gọi còn lại sang trái 1 ô nhớ** -> tốn **$O(n)$**. Vào giờ cao điểm khi có hàng nghìn cuộc gọi chờ, tổng đài sẽ bị chậm dần rõ rệt. Trong khi đó `LinkedQueue.dequeue()` chỉ đổi đúng 1 con trỏ `head` nên luôn giữ tốc độ **$O(1)$**.
