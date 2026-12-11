# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | Mỗi hóa đơn một dòng `<stt>. <tiền>`, rồi `Điểm: <p> - Hạng: <hạng>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 2 | Số tiền (chuỗi) | `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | Ngoài 1.000-5.000.000 hoặc không phải số nguyên (`500`, `12.5`, `abc`, trống): `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; lịch sử giữ nguyên |
| 3 | Ngưỡng (chuỗi) | `Có <k> hóa đơn từ <ngưỡng> trở lên.` (bằng ngưỡng cũng tính) | Không phải số nguyên dương: `Lỗi: Ngưỡng phải là số nguyên dương`; lịch sử rỗng thì đếm ra 0 |
| 4 | Không nhập | `Hóa đơn lớn nhất: <tiền>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| Menu | Lựa chọn (chuỗi) | Gọi chức năng 1-4; `5` in `Cảm ơn quý khách. Hẹn gặp lại!` rồi dừng | `x`, `7`, `2.5`, Enter trống: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |

Hóa đơn dưới 10.000đ được 0 điểm (`9999 // 10000 = 0`); đúng 10.000đ được 1 điểm.

## 2. Luồng chương trình

```
bills = make_bills()
lặp mãi:
    in menu, đọc lựa chọn
    1: in danh sách + điểm + hạng (rỗng thì in thông báo)
    2: hỏi số tiền; add_bill; ValueError thì in "Lỗi: ..."; thành công in điểm mới
    3: hỏi ngưỡng; sai thì in lỗi; đúng thì in count_big
    4: largest; None thì in "Chưa có hóa đơn nào."
    5: in lời chào, thoát
    khác: in "Lựa chọn không hợp lệ ..." rồi lặp lại
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `total_points(bills)` | List rỗng: 0 điểm | `bills[0] // 10000 + total_points(bills[1:])` | Mỗi lần list ngắn đi 1 phần tử, cuối cùng rỗng |
| `count_big(bills, threshold)` | List rỗng: 0 | Phần tử đầu `>= threshold` thì `1 + count_big(bills[1:], threshold)`, ngược lại `count_big(bills[1:], threshold)` | List ngắn đi 1 mỗi lần |
| `largest(bills)` | List rỗng: `None`; một phần tử: chính phần tử đó | Lưu `rest_largest = largest(bills[1:])` rồi chọn số lớn hơn giữa `bills[0]` và `rest_largest` | List ngắn đi 1 mỗi lần, về 1 phần tử (hoặc rỗng) |

Chuỗi lời gọi của `total_points([45000, 120000, 59000])`:

```
total_points([45000, 120000, 59000])
  = 4 + total_points([120000, 59000])
      = 12 + total_points([59000])
          = 5 + total_points([])
              = 0
  quay lên: 5 + 0 = 5; 12 + 5 = 17; 4 + 17 = 21
```

Kết quả 21 điểm.

## 4. Hội viên có 5.000 hóa đơn

Mỗi lời gọi đệ quy chưa xong chiếm một khung trên call stack, nên 5.000 hóa đơn cần khoảng 5.000 tầng, vượt giới hạn mặc định của Python (khoảng 1.000 tầng). Đã chạy thử: cả `total_points` và `largest` đều báo `RecursionError`. Bộ nhớ của đệ quy cũng là O(n) so với O(1) của vòng lặp. Với lịch sử dài như vậy phải viết lại bằng vòng lặp (hoặc tính dồn điểm khi thêm hóa đơn); bài này chỉ yêu cầu đệ quy để luyện tư duy.