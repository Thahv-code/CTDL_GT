# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | Sơ đồ ghế (mỗi hàng một dòng, dòng cuối là màn hình) và `Còn trống <a>/<n> ghế` | Không có |
| 2 | Tên ghế (chuỗi, chữ thường được, ví dụ `a5`) | `Đã đặt ghế <ghế>.` | `Lỗi: Ghế không hợp lệ` (`5B`, `CC5`, rỗng); `Lỗi: Ghế ngoài phòng chiếu` (`F1`, `A11`, `A0`); `Lỗi: Ghế <ghế> đã có người đặt` |
| 3 | Tên ghế (chuỗi) | `Đã hủy ghế <ghế>.` | Như chức năng 2 với hai lỗi định dạng và phạm vi; `Lỗi: Ghế <ghế> chưa được đặt` |
| 4 | Số người k (chuỗi) | `Gợi ý: <ghế đầu> đến <ghế cuối>` | Không có khối đủ lớn: `Không còn đủ ghế liền nhau.`; k ngoài 1-10 hoặc không phải số: `Lỗi: Số người phải là số nguyên từ 1 đến 10`. Biên: k = 10 thì khối cả hàng (B1 đến B10), khối nằm cuối hàng vẫn tìm được |
| Menu | Lựa chọn (chuỗi) | Gọi chức năng 1-4; `5` in `Chúc quý khách xem phim vui vẻ!` rồi dừng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |

## 2. Luồng chương trình

```
hall = make_sample_hall()
lặp mãi:
    in menu, đọc lựa chọn
    1: in render(hall) và "Còn trống a/n ghế"
    2 hoặc 3: hỏi tên ghế; book / cancel; ValueError thì in "Lỗi: ..."
    4: hỏi k; k ngoài 1-10 thì in lỗi; find_block rồi in gợi ý hoặc "không đủ"
    5: in lời chào, thoát
    khác: in "Lựa chọn không hợp lệ ..." rồi lặp lại

find_block(hall, k):
    với mỗi hàng, duyệt từ trái sang phải một lượt:
        gặp ghế trống: run += 1; run == k thì trả về (ghế đầu, ghế cuối)
        gặp ghế đã đặt: run = 0
    hết các hàng mà chưa thấy: trả None
```

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

`[["."] * 3] * 2` tạo **một** list hàng `["." , ".", "."]` rồi lặp tham chiếu của nó 2 lần:

```
hall ──> [ ref0, ref1 ]
            │     │
            └──┬──┘
               v
          [".", ".", "."]     (cùng một list)
```

Kiểm chứng: `bad[0] is bad[1]` ra `True`. Đặt `bad[0][1] = "X"` thì cả hai hàng cùng đổi: `[['.', 'X', '.'], ['.', 'X', '.']]`. Đây là lỗi đặt A3 làm đặt luôn B3, C3, D3, E3.

Cách tạo dùng trong bài: `[["."] * cols for _ in range(rows)]`. Mỗi lần lặp tạo một list hàng mới:

```
hall ──> [ ref0, ref1 ]
            │     │
            v     v
   [".", ".", "."]   [".", ".", "."]    (hai list riêng)
```

Kiểm chứng: `good[0] is good[1]` ra `False`. Đặt `good[0][1] = "X"` chỉ đổi hàng A: `[['.', 'X', '.'], ['.', '.', '.']]`. Trong mỗi hàng, `["."] * cols` an toàn vì các phần tử là chuỗi bất biến.

## 4. Công thức chỉ số và Big-O

Đổi tên ghế (ví dụ `C5`) thành chỉ số: hàng = `ord("C") - ord("A")` = 2; ghế = số - 1 = 4. Vậy `C5` là `hall[2][4]`. Chiều ngược lại: `chr(65 + hàng)` và `ghế + 1`.

R là số hàng, C là số ghế mỗi hàng.

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đặt ghế (`book`), hủy ghế | O(1) | Đổi tên ghế thành chỉ số bằng phép tính, rồi truy cập `hall[hàng][ghế]` trực tiếp |
| Đếm ghế trống (`free_count`) | O(R × C) | Phải xét mọi ô của mọi hàng |
| Tìm khối ghế (`find_block`) | O(R × C) | Mỗi ô xét tối đa một lần (mỗi hàng duyệt một lượt, không quét lại từng khối k ghế), không phụ thuộc k |
| Tạo phòng (`make_hall`) | O(R × C) | Tạo R list, mỗi list C ô |