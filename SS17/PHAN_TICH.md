# Phân tích lỗi: báo cáo số phép so sánh

## 1. Mỗi dòng dem += 1 đang đếm gì

| Hàm | Vị trí bộ đếm | Thực ra đếm |
|---|---|---|
| Selection | Sau vòng `for j`, trước lệnh đổi chỗ `a[i], a[min_index] = ...` | Số lượt của vòng ngoài (cũng là số lần đổi chỗ vô điều kiện), tức `n - 1`, không phải số phép so sánh trong vòng trong. |
| Bubble | Bên trong khối `if a[j] > a[j + 1]`, cạnh lệnh đổi chỗ | Số lần đổi chỗ (số cặp nghịch thế được hoán vị), không phải số phép so sánh. Các lần so sánh không đổi chỗ không được đếm. |
| Insertion | Bên trong thân `while j >= 0 and a[j] > key`, cạnh lệnh dịch `a[j + 1] = a[j]` | Số lần dịch phần tử sang phải (các lần `a[j] > key` đúng), không đếm lần so sánh cuối làm vòng lặp dừng (`a[j] <= key`). |

## 2. Selection trên list đã xếp

Xét `a = [12, 18, 25, 31, 40]`, `n = 5`, `for i in range(4)`:

- Lượt `i = 0`: `j` chạy `1, 2, 3, 4` → vòng trong chạy **4 lần** (4 phép so sánh), `min_index` vẫn là `0`.
- Lượt `i = 1`: `j` chạy `2, 3, 4` → **3 lần**.
- Lượt `i = 2`: `j` chạy `3, 4` → **2 lần**.
- Lượt `i = 3`: `j` chạy `4` → **1 lần**.

Tổng số phép so sánh thật: `4 + 3 + 2 + 1 = 10 = n(n - 1)/2`.

Mã hiện tại chỉ báo `4` vì `dem += 1` nằm sau vòng trong và tăng đúng một lần cho mỗi lượt `i` (4 lượt), tức là đếm số lượt/số lần đổi chỗ chứ không đếm các phép so sánh bên trong.

## 3. Bubble trên list gần xếp xong

Xét `a = [12, 25, 18, 31, 40]`:

- Lượt `i = 0` (`j = 0..3`):
  - `j = 0`: so `12` và `25` → `12 > 25` sai, không đổi chỗ.
  - `j = 1`: so `25` và `18` → `25 > 18` đúng, **đổi chỗ** → `[12, 18, 25, 31, 40]`.
  - `j = 2`: so `25` và `31` → sai, không đổi chỗ.
  - `j = 3`: so `31` và `40` → sai, không đổi chỗ.
  - Lượt này có 4 phép so sánh, 1 lần đổi chỗ; `swapped = True` nên tiếp tục.
- Lượt `i = 1` (`j = 0..2`):
  - `j = 0`: so `12` và `18` → sai.
  - `j = 1`: so `18` và `25` → sai.
  - `j = 2`: so `25` và `31` → sai.
  - Lượt này có 3 phép so sánh, không đổi chỗ; `swapped = False` nên dừng sớm.

Tổng số phép so sánh thật: `4 + 3 = 7`.

Mã hiện tại báo `1` vì bộ đếm chỉ tăng ở lần đổi chỗ duy nhất (`25` và `18`).

## 4. Insertion trên list gần xếp xong

Xét `a = [12, 25, 18, 31, 40]`:

- `i = 1`, `key = 25`, `j = 0`: so `12 > 25` sai → dừng vì `a[j] > key` sai. Có **1** phép so sánh dữ liệu, lần so làm dừng **phải được đếm**.
- `i = 2`, `key = 18`, `j = 1`:
  - `j = 1`: `j >= 0` đúng, so `25 > 18` đúng → dịch `25` sang phải, `j = 0`.
  - `j = 0`: `j >= 0` đúng, so `12 > 18` sai → dừng vì `a[j] > key` sai. Lần so làm dừng này cũng phải được đếm.
  - Có **2** phép so sánh dữ liệu.
- `i = 3`, `key = 31`, `j = 2`: so `25 > 31` sai → dừng. Có **1** phép so sánh.
- `i = 4`, `key = 40`, `j = 3`: so `31 > 40` sai → dừng. Có **1** phép so sánh.

Tổng số phép so sánh thật: `1 + 2 + 1 + 1 = 5`.

Ở các lượt trên, vòng dịch đều dừng vì điều kiện dữ liệu `a[j] > key` sai (lần so sánh này **không được đếm** trong mã cũ vì `dem += 1` nằm trong thân `while`). Mã cũ chỉ báo `1` (chỉ đếm lần dịch `25` ở `i = 2`). Khi tách điều kiện thành `while j >= 0` và đặt bộ đếm ngay trước `if a[j] > key`, cả lần so làm dừng cũng được đếm; trường hợp `j < 0` thoát vòng mà không có phép so sánh dữ liệu nào nên không tăng `dem`.

## 5. Vì sao dòng xếp ngược trùng số đúng

Với list xếp ngược, **mọi** phép so sánh dữ liệu trong Bubble và Insertion đều dẫn tới thao tác mà bộ đếm cũ đang đếm:

- Bubble: mọi cặp kề `a[j] > a[j + 1]` đều đúng nên cặp nào cũng đổi chỗ. Số lần đổi chỗ = số phép so sánh = `n(n - 1)/2`.
- Insertion: mọi phần tử đều nhỏ hơn toàn bộ phần tiền tố nên mọi lần so `a[j] > key` đều đúng và đều dịch. Vòng lặp chỉ thoát vì `j < 0`, không có lần so `a[j] <= key` nào để bị bỏ sót. Số lần dịch = số phép so sánh = `n(n - 1)/2`.

Vì vậy chỉ riêng dòng dữ liệu xếp ngược (nơi "số lần đổi chỗ/dịch" bằng "số phép so sánh") mới trùng với kết quả đúng; các loại dữ liệu khác bị đếm thiếu. Với Selection, mọi list đều có cùng số phép so sánh `n(n - 1)/2` nên lỗi đếm số lượt `n - 1` lộ rõ ở mọi dòng.

## 6. Bảng sau khi sửa và thuật toán nên dùng

| Dữ liệu (n = 5) | Selection | Bubble | Insertion |
|---|---:|---:|---:|
| đã xếp | 10 | 4 | 4 |
| gần xếp xong | 10 | 7 | 5 |
| xáo trộn | 10 | 9 | 8 |
| xếp ngược | 10 | 10 | 10 |

Nhận xét và lựa chọn:

- **Đã xếp**: Bubble hoặc Insertion (có cờ dừng sớm / dừng ngay ở lần so đầu) chỉ tốn `n - 1 = 4` phép so sánh, nên dùng **Insertion** hoặc **Bubble có cờ** (Insertion không cần cờ và dừng tự nhiên). Không dùng Selection vì luôn tốn `n(n - 1)/2`.
- **Gần xếp xong** (vài món đổi giá): **Insertion** rẻ nhất (5 phép so sánh) vì chỉ dịch các phần tử lệch; nên dùng Insertion.
- **Xáo trộn**: **Insertion** (8) rẻ hơn Bubble (9) và Selection (10) trong ví dụ này; với dữ liệu ngẫu nhiên cả Bubble và Insertion đều trung bình khoảng `n²/4`, Insertion thường nhỉnh hơn do ít phép so sánh/gán hơn. Nên dùng **Insertion** (hoặc thuật toán chia để trị như Merge/Quick nếu list lớn hơn nhiều, nhưng trong phạm vi ba thuật toán này chọn Insertion).
- **Xếp ngược**: cả ba đều `n(n - 1)/2 = 10` phép so sánh. Về số phép so sánh ngang nhau; nếu xét thêm số lần đổi chỗ/dịch, **Selection** chỉ đổi chỗ `n - 1` lần (ít ghi dữ liệu hơn) nên thường được chọn cho list xếp ngược, hoặc Bubble/Insertion đều chấp nhận được nếu chỉ quan tâm số phép so sánh. (Trong ba thuật toán, Selection có ưu thế về số lần ghi.)

Tóm lại: dữ liệu gần xếp/đã xếp ưu tiên **Insertion**; dữ liệu xếp ngược ưu tiên **Selection** nếu cần giảm số lần đổi chỗ; Selection không phù hợp cho list nhỏ gần xếp vì luôn `n(n - 1)/2`.

## 7. Đếm thêm `j >= 0`

Trong `while j >= 0 and a[j] > key`, điều kiện `j >= 0` là kiểm tra biên chỉ số, không phải so sánh hai phần tử dữ liệu. Nếu đếm thêm mỗi lần kiểm tra `j >= 0` (đếm cả hai điều kiện):

- **Đã xếp** (`n = 5`): mỗi `i` kiểm tra `j >= 0` một lần (đúng) rồi so `a[j] > key` một lần (sai) → `2` phép/lượt, tổng `2(n - 1) = 8` thay vì `4` (gấp đôi).
- **Gần xếp xong** (`n = 5`): mỗi lần vào `while` đều có `j >= 0` đúng, cộng thêm cùng số lần so dữ liệu, không có lần `j` nào âm → tổng cũng gấp đôi: `10` thay vì `5`.
- **Xếp ngược** (`n = 5`): mỗi `i` có `i` lần `j >= 0` đúng kèm `i` lần so dữ liệu đúng, cộng thêm `1` lần `j >= 0` sai khi `j = -1` để thoát vòng. Tổng `Σ(2i + 1)` với `i = 1..4` = `2·10 + 4 = 24` thay vì `10`. Với `n` phần tử: `n(n - 1) + (n - 1) = n² - 1`.
- Tổng quát: số đếm tăng thêm các lần kiểm tra `j >= 0` (mỗi lần so dữ liệu đi kèm một lần `j >= 0` đúng, cộng thêm tối đa `n - 1` lần `j >= 0` sai khi vòng dịch chạy hết tiền tố).

Kết luận "gấp đôi `n` thì số đếm gấp bao nhiêu lần" **không đổi về bậc tăng trưởng**:

- List đã xếp: vẫn tuyến tính `Θ(n)`; gấp đôi `n` thì số đếm gấp đôi (hệ số 2 thay vì 1).
- List xếp ngược: vẫn bậc hai `Θ(n²)`; gấp đôi `n` thì số đếm gấp khoảng 4 lần (`n² - 1` vẫn là bậc hai).
- Chỉ hệ số hằng thay đổi (tăng khoảng gấp đôi, thêm tối đa `n - 1` lần kiểm tra biên), không làm đổi kết luận độ phức tạp.

## 8. Bộ dữ liệu thử

| Dữ liệu | Selection | Bubble | Insertion |
|---|---:|---:|---:|
| List rỗng `[]` (`n = 0`) | 0 | 0 | 0 |
| Một phần tử `[42]` (`n = 1`) | 0 | 0 | 0 |
| 100 phần tử đã xếp (`n = 100`) | 4950 | 99 | 99 |
| 100 phần tử xếp ngược (`n = 100`) | 4950 | 4950 | 4950 |

Giải thích nhanh: Selection luôn `n(n - 1)/2` (với `n = 0, 1` công thức cho 0; `n = 100` cho 4950). Bubble có cờ và Insertion trên list đã xếp chỉ tốn `n - 1` phép so sánh (99); trên list xếp ngược cả hai tốn `n(n - 1)/2 = 4950`.
