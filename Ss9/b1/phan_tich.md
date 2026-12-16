# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem danh sách** | - `cách xem`: chuỗi (`"1"` hoặc `"2"`).<br>- `từ vị trí`: số nguyên `k` ($1 \le k \le n$) nếu chọn `"2"`. | - Chọn `1`: In chuỗi `to_text()` và `Tổng: <n> khách`.<br>- Chọn `2`: In tối đa 3 dòng dạng `<vị trí>. <mã khách>` (trang cuối bắt đầu ở `n - 1` chỉ in 2 khách). | - Menu phụ khác `1`, `2`: `Lựa chọn không hợp lệ.`<br>- Danh sách rỗng khi xem trang: `Danh sách đang trống.`<br>- Vị trí sai (`0`, `< 0`, `> n`, không phải số nguyên): `Vị trí phải là số nguyên từ 1 đến <n>.` |
| **2. Khách đặt cọc** | - `mã khách`: chuỗi (chuẩn hóa in hoa, mẫu `KH` + 3 chữ số, vd: `KH106`). | - Thêm khách vào vị trí `n + 1`, in: `Đã nhận cọc của <MÃ>, vị trí <n>.` | - Mã sai định dạng: `Mã khách không hợp lệ (ví dụ: KH106).`<br>- Mã đã tồn tại: `Mã khách <MÃ> đã tồn tại.` |
| **3. Chèn khách ưu tiên** | - `mã khách`: chuỗi.<br>- `vị trí chèn`: số nguyên `k` ($1 \le k \le n + 1$). | - Chèn khách vào vị trí `k`, in: `Đã chèn <MÃ> vào vị trí <k>.` | - Kiểm tra **mã trước vị trí**: mã sai dạng hoặc trùng báo lỗi ngay như chức năng 2.<br>- Vị trí sai (`0`, `> n + 1`, chữ): `Vị trí phải là số nguyên từ 1 đến <n + 1>.` |
| **4. Hủy suất theo vị trí** | - `vị trí hủy`: số nguyên `k` ($1 \le k \le n$). | - Xóa node tại `k`, in: `Đã hủy suất của <MÃ> tại vị trí <k>.` | - Danh sách rỗng ($n = 0$): `Danh sách đang trống.` (báo ngay, không hỏi vị trí).<br>- Vị trí sai (`0`, `> n`, chữ): `Vị trí phải là số nguyên từ 1 đến <n>.` |
| **5. Thoát** | - Lựa chọn menu chính: chuỗi (`"1"` đến `"5"`). | - Chọn `5`: In lời chào và kết thúc chương trình. | - Nhập menu chính khác `1`–`5`: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

    Khởi tạo danh sách mẫu ds = make_list() (KH101 -> KH105)
    Lặp vô hạn:
        In menu chính (1. Xem danh sách | 2. Khách đặt cọc | 3. Chèn ưu tiên | 4. Hủy suất | 5. Thoát)
        Đọc lựa chọn từ người dùng:
        - Nếu chọn "1" (Xem danh sách):
            In menu phụ ("1. Toàn bộ  2. Một trang 3 khách")
            Nếu chọn "1": In ds.to_text() và "Tổng: <size> khách"
            Nếu chọn "2":
                Nếu ds rỗng -> báo "Danh sách đang trống.", quay lại menu chính
                Đọc vị trí k -> nếu sai định dạng hoặc ngoài [1, size] -> báo lỗi
                Gọi ds.page(k, 3) và in từng khách kèm số thứ tự
            Khác -> báo "Lựa chọn không hợp lệ."
        - Nếu chọn "2" (Khách đặt cọc):
            Đọc mã khách (trim + upper)
            Nếu mã sai dạng hoặc đã tồn tại -> báo lỗi, quay lại menu chính
            Gọi ds.add_last(mã) và in "Đã nhận cọc của <MÃ>, vị trí <size>."
        - Nếu chọn "3" (Chèn khách ưu tiên):
            Đọc mã khách (trim + upper)
            Nếu mã sai dạng hoặc đã tồn tại -> báo lỗi ngay, không hỏi vị trí
            Đọc vị trí k -> nếu sai định dạng hoặc ngoài [1, size + 1] -> báo lỗi
            Gọi ds.insert_at(k, mã) và in "Đã chèn <MÃ> vào vị trí <k>."
        - Nếu chọn "4" (Hủy suất theo vị trí):
            Nếu ds rỗng -> báo "Danh sách đang trống.", không hỏi vị trí
            Đọc vị trí k -> nếu sai định dạng hoặc ngoài [1, size] -> báo lỗi
            Gọi mã = ds.remove_at(k) và in "Đã hủy suất của <MÃ> tại vị trí <k>."
        - Nếu chọn "5" (Thoát):
            In lời chào và thoát vòng lặp
        - Khác:
            Báo "Lựa chọn không hợp lệ."

## 3. Sơ đồ con trỏ khi chèn, hủy

**a) Chèn vào vị trí 1 (Đầu danh sách):**
- `new_node.next` trỏ tới `head` cũ, sau đó đổi `head = new_node`.
- Nếu danh sách ban đầu rỗng (`tail is None`), đổi cả `tail = new_node`.

      Trước:  head -> [KH101] -> [KH102] -> None
                       ^
      Chèn:   [KH999] -+
      Sau:    head -> [KH999] -> [KH101] -> [KH102] -> None

**b) Chèn vào vị trí giữa `k` ($1 < k \le n$):**
- Duyệt `prev` đến node vị trí `k - 1`. Đổi `new_node.next = prev.next` và `prev.next = new_node`.
- `head` và `tail` giữ nguyên.

      Trước:  ... -> [prev (k-1)] ---------> [node (k)] -> ...
                          |                      ^
      Chèn:               +-> [new_node] --------+

**c) Chèn vào vị trí `n + 1` (Cuối danh sách):**
- Đổi `tail.next = new_node`, sau đó đổi `tail = new_node`. (`head` giữ nguyên).

      Trước:  ... -> [KH105 (tail)] -> None
      Sau:    ... -> [KH105] -> [KH106 (tail)] -> None

**d) Hủy ở vị trí `n` (Cuối danh sách):**
- Duyệt `prev` đến node vị trí `n - 1`. Đổi `prev.next = None`, sau đó đổi `tail = prev`.
- (Trường hợp đặc biệt: nếu hủy vị trí `1` thì đổi `head = head.next`; nếu danh sách chỉ có 1 phần tử thì cả `head` và `tail` đều thành `None`).

      Trước:  ... -> [prev (n-1)] -> [node (n, tail)] -> None
      Sau:    ... -> [prev (n-1, tail)] -> None

## 4. Số node đi qua và Big-O

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| `get(k)` | `k - 1` bước từ `head` để chạm tới node thứ `k` (tối đa `n - 1` node). | $O(n)$ |
| `insert_at(k, code)` | `0` node nếu `k = 1` hoặc `k = n + 1` (dùng `tail`); `k - 1` node để dừng ở node `k - 1` nếu chèn giữa. | $O(n)$ |
| `remove_at(k)` | `0` node nếu `k = 1`; `k - 1` node để dừng ở node `k - 1` (kể cả khi `k = n` vì danh sách đơn không có con trỏ lùi). | $O(n)$ |
| `page(k, 3)` | `k - 1` node để tới vị trí bắt đầu `k`, cộng thêm tối đa `3` bước đọc trang (`k + 2` node). | $O(n)$ |

## 5. So với list Python

Khi **chèn ở vị trí 1 (đầu danh sách)**:
- **Danh sách liên kết đơn:** Chỉ tốn **$O(1)$** (đúng 2 phép gán con trỏ `new_node.next = head` và `head = new_node`), không phụ thuộc vào số lượng khách đang có trong danh sách.
- **List Python (mảng động):** Tốn **$O(n)$** vì phải dịch chuyển toàn bộ `n` phần tử hiện có sang phải 1 ô nhớ (`index` từ `0..n-1` sang `1..n`) để tạo khoảng
