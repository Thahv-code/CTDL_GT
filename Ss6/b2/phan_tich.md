# Phân tích lỗi: bảng giá cước theo km

## 1. last() với bảng 4 mức

`last()` gọi `self.get(self.size())` tức `get(4)`. Với 4 mức, chỉ số hợp lệ là 0 đến 3 nên chỉ số 4 không hợp lệ theo đặc tả. Mức cuối nằm ở chỉ số `size() - 1`. Sửa: `return self.get(self.size() - 1)`.

## 2. Điều kiện trong _check; vì sao lỗi là list index out of range

Điều kiện cũ `i < 0 or i > self.size()` báo lỗi khi `i < 0` hoặc `i > 4`, nên cho qua chỉ số từ 0 đến 4 (4 là chỉ số sai). Đặc tả chỉ cho 0 đến size() - 1 = 3. Chỉ số 4 lọt qua `_check` rồi `self._data[4]` làm list báo `list index out of range`, không phải thông báo của đặc tả. Sửa: `i < 0 or i >= self.size()`.

| Chỉ số | Đặc tả | _check của mã hiện tại |
|---|---|---|
| -1 | Ngoài phạm vi, báo lỗi | Báo lỗi đúng (`i < 0`) |
| 3 | Hợp lệ (mức cuối) | Cho qua, đúng |
| 4 | Ngoài phạm vi, báo lỗi | Cho qua sai (`4 > 4` là sai), sau đó list báo lỗi khó hiểu |

## 3. _data và size() sau set(1, 11000)

Mã hiện tại: `_data = [12000, 11000, 10000, 9000, 8000]` và `size() = 5`. Nguyên nhân là `set` dùng `self._data.insert(i, value)` (chèn thêm) thay vì thay giá. `insert` ở chỉ số 1 dịch 3 tham chiếu (10000, 9000, 8000) sang phải, tức n - i = 4 - 1 = 3; tổng quát O(n). Sửa: `self._data[i] = value` (thay tại chỗ).

## 4. Big-O sau khi sửa

| Thao tác | Big-O |
|---|---|
| get | O(1) |
| set | O(1) |
| size | O(1) |
| last | O(1) |

`_check` chỉ so sánh vài số và `len()` là O(1), nên cả bốn thao tác đều O(1).

## 5. Vì sao không đọc thẳng _data

`_data` là chi tiết cài đặt. Các nhóm khác chỉ nên dựa vào đặc tả (`get`, `set`, `size`, `last`). Nếu họ đọc `table._data[-1]` thì:
- Khi nhóm định giá đổi cách lưu (ví dụ sang tuple, dict, mảng khác), mọi nơi đọc thẳng `_data` sẽ hỏng.
- Bỏ qua việc kiểm tra và thông báo lỗi trong đặc tả (ví dụ bảng rỗng cho lỗi list khác, không phải `Chỉ số ngoài phạm vi bảng giá`).
- Dễ sửa nhầm `_data` làm lệch số mức giá mà lớp không biết.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Bảng 1 mức `[15000]`: `last()`, `size()` | 15000, 1 | 15000, 1 (mã cũ: `last()` báo lỗi list) |
| Bảng 4 mức, `get(4)` (chỉ số bằng size()) | `IndexError("Chỉ số ngoài phạm vi bảng giá")` | Đúng thông báo (mã cũ: `list index out of range`) |
| Bảng 4 mức, `get(-1)` (chỉ số âm) | `IndexError("Chỉ số ngoài phạm vi bảng giá")` | Đúng thông báo |
| Bảng 4 mức, `set(3, 7500)` (sửa mức cuối) | `_data = [12000, 10000, 9000, 7500]`, `size() = 4`, `last() = 7500` | Đúng (mã cũ: mức cuối bị dịch, size = 5) |