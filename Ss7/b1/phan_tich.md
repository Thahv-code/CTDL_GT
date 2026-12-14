# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | Mỗi thuốc một dòng `<i>. <mã> \| <tên> \| <số hộp> hộp`, rồi `Đang lưu <size>/<capacity> ô, đã chép <copies> lần` | Ô trống không phải thuốc: chỉ in `size` thuốc đầu (quầy 5 thuốc có 8 ô thì in 5 dòng) |
| 2 | Mã, tên, số hộp (3 chuỗi) | Mã đã có: `Đã cộng thêm <mã>: còn <n> hộp.` (bỏ qua tên); mã mới: `Đã thêm mới <mã>: còn <n> hộp.` | `Lỗi: Mã thuốc phải có dạng LC và 3 chữ số`; `Lỗi: Số hộp phải là số nguyên dương` (với `0`, âm, số thực, chữ, trống); `Lỗi: Tên thuốc không được để trống` (chỉ với mã mới); quầy giữ nguyên |
| 3 | Mã thuốc (chuỗi) | `Vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã).` (vị trí tính từ 1; không phân biệt hoa thường) | `Không có thuốc này (so sánh <k> mã).` với k bằng số thuốc |
| 4 | Mã thuốc, số hộp bán (2 chuỗi) | `Đã bán <số> hộp <mã>: còn <n> hộp.` (bán đúng bằng số đang có thì còn 0) | `Lỗi: Không có thuốc <MÃ>`; `Lỗi: Số hộp phải là số nguyên dương`; `Lỗi: Không đủ hàng: còn <n> hộp`; quầy giữ nguyên |
| Menu | Lựa chọn (chuỗi) | Gọi chức năng 1-4; `5` in `Đã đóng quầy. Chúc sức khỏe!` rồi dừng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |

Đề không quy định câu thông báo khi bán thành công, nên mình dùng `Đã bán <số> hộp <mã>: còn <n> hộp.`

## 2. Luồng chương trình

```
shelf = make_shelf()
lặp mãi:
    in menu, đọc lựa chọn
    1: in từng thuốc (shelf.items()) rồi dòng size/capacity/copies
    2: hỏi mã, tên, số hộp; receive; ValueError thì in "Lỗi: ..."
    3: hỏi mã; find (ghi lại checks trước và sau); in vị trí hoặc "không có"
    4: hỏi mã, số hộp; sell; ValueError thì in "Lỗi: ..."
    5: in lời chào, thoát
    khác: in "Lựa chọn không hợp lệ ..." rồi lặp lại

append(item):
    nếu size == capacity: _resize(capacity * 2)   # tạo vùng mới, chép size phần tử, copies += size
    _data[size] = item; size += 1
```

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép khi thêm n thuốc: các lần đổi vùng chép 1, 2, 4, ..., tức tổng nhỏ hơn 2n (đúng bằng 2^k - 1 khi n = 2^k, và 15 khi thêm 9 thuốc; 100.000 thuốc chép 131.071 lần). Chi phí là O(n) cho n lần thêm, nên chia đều ra thì mỗi lần thêm vào cuối tốn trung bình O(1) (khấu hao): lần thêm đắt (đổi vùng) hiếm, càng về sau càng cách xa nhau gấp đôi.

## 4. Tìm theo mã và Big-O

Số lần so sánh của `find` với quầy mẫu 3 thuốc: mã ở đầu (LC101) 1 lần, mã ở cuối (LC103) 3 lần, mã không có 3 lần. Với n thuốc: tốt nhất 1, xấu nhất n.

| Thao tác | Big-O | Lý do |
|---|---|---|
| `append`, không đổi vùng | O(1) | Gán một ô và tăng size |
| `append`, có đổi vùng | O(n) | Chép size phần tử sang vùng mới (khấu hao vẫn O(1)) |
| `find` | O(n) xấu nhất, O(1) tốt nhất | Duyệt tuần tự đến khi thấy, xấu nhất n lần so sánh |
| `items` | O(n) | Lấy size phần tử đầu, không lấy ô trống |# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | Mỗi thuốc một dòng `<i>. <mã> \| <tên> \| <số hộp> hộp`, rồi `Đang lưu <size>/<capacity> ô, đã chép <copies> lần` | Ô trống không phải thuốc: chỉ in `size` thuốc đầu (quầy 5 thuốc có 8 ô thì in 5 dòng) |
| 2 | Mã, tên, số hộp (3 chuỗi) | Mã đã có: `Đã cộng thêm <mã>: còn <n> hộp.` (bỏ qua tên); mã mới: `Đã thêm mới <mã>: còn <n> hộp.` | `Lỗi: Mã thuốc phải có dạng LC và 3 chữ số`; `Lỗi: Số hộp phải là số nguyên dương` (với `0`, âm, số thực, chữ, trống); `Lỗi: Tên thuốc không được để trống` (chỉ với mã mới); quầy giữ nguyên |
| 3 | Mã thuốc (chuỗi) | `Vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã).` (vị trí tính từ 1; không phân biệt hoa thường) | `Không có thuốc này (so sánh <k> mã).` với k bằng số thuốc |
| 4 | Mã thuốc, số hộp bán (2 chuỗi) | `Đã bán <số> hộp <mã>: còn <n> hộp.` (bán đúng bằng số đang có thì còn 0) | `Lỗi: Không có thuốc <MÃ>`; `Lỗi: Số hộp phải là số nguyên dương`; `Lỗi: Không đủ hàng: còn <n> hộp`; quầy giữ nguyên |
| Menu | Lựa chọn (chuỗi) | Gọi chức năng 1-4; `5` in `Đã đóng quầy. Chúc sức khỏe!` rồi dừng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |

Đề không quy định câu thông báo khi bán thành công, nên mình dùng `Đã bán <số> hộp <mã>: còn <n> hộp.`

## 2. Luồng chương trình

```
shelf = make_shelf()
lặp mãi:
    in menu, đọc lựa chọn
    1: in từng thuốc (shelf.items()) rồi dòng size/capacity/copies
    2: hỏi mã, tên, số hộp; receive; ValueError thì in "Lỗi: ..."
    3: hỏi mã; find (ghi lại checks trước và sau); in vị trí hoặc "không có"
    4: hỏi mã, số hộp; sell; ValueError thì in "Lỗi: ..."
    5: in lời chào, thoát
    khác: in "Lựa chọn không hợp lệ ..." rồi lặp lại

append(item):
    nếu size == capacity: _resize(capacity * 2)   # tạo vùng mới, chép size phần tử, copies += size
    _data[size] = item; size += 1
```

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép khi thêm n thuốc: các lần đổi vùng chép 1, 2, 4, ..., tức tổng nhỏ hơn 2n (đ`úng bằng 2^k - 1 khi n = 2^k, và 15 khi thêm 9 thuốc; 100.000 thuốc chép 131.071 lần). Chi phí là O(n) cho n lần thêm, nên chia đều ra thì mỗi lần thêm vào cuối tốn trung bình O(1) (khấu hao): lần thêm đắt (đổi vùng) hiếm, càng về sau càng cách xa nhau gấp đôi.

## 4. Tìm theo mã và Big-O

Số lần so sánh của `find` với quầy mẫu 3 thuốc: mã ở đầu (LC101) 1 lần, mã ở cuối (LC103) 3 lần, mã không có 3 lần. Với n thuốc: tốt nhất 1, xấu nhất n.

| Thao tác | Big-O | Lý do |
|---|---|---|
| `append`, không đổi vùng | O(1) | Gán một ô và tăng size |
| `append`, có đổi vùng | O(n) | Chép size phần tử sang vùng mới (khấu hao vẫn O(1)) |
| `find` | O(n) xấu nhất, O(1) tốt nhất | Duyệt tuần tự đến khi thấy, xấu nhất n lần so sánh |
| `items` | O(n) | Lấy size phần tử đầu, không lấy ô trống |