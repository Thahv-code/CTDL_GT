# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Tiền gửi (chuỗi), lãi suất %/năm (chuỗi) | `Đã lưu: gửi <tiền>, lãi <r>%/năm.` | `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`; `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân`; thông tin cũ giữ nguyên |
| 2 | Số tháng n (chuỗi) | `Sau <n> tháng: <tiền>` | Chưa làm chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; n ngoài 1-600 hoặc không phải số: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600` |
| 3 | Số tiền mục tiêu (chuỗi) | `Cần <k> tháng để đạt <tiền>.` (mục tiêu không lớn hơn tiền gửi: 0 tháng) | Chưa nhập thông tin: nhắc chức năng 1; mục tiêu sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`; lãi tháng bằng 0: `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`; quá 600 tháng: `Lỗi: Cần hơn 600 tháng để đạt mục tiêu` |
| 4 | Số năm (chuỗi) | Mỗi năm một dòng `Năm <i>: <tiền>` | Chưa nhập thông tin: nhắc chức năng 1; năm ngoài 1-50: `Lỗi: Số năm phải là số nguyên từ 1 đến 50` |
| Menu | Lựa chọn (chuỗi) | Gọi chức năng 1-4; `5` in `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` rồi dừng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |

## 2. Luồng chương trình

```
principal, rate_bp = chưa có
lặp mãi:
    in menu, đọc lựa chọn
    5: in lời chào, thoát
    không thuộc 1-5: in "Lựa chọn không hợp lệ ...", lặp lại
    thử (ValueError thì in "Lỗi: <thông báo>"):
        1: parse_money, parse_rate, lưu, in thông tin
        2-4: chưa có thông tin thì nhắc chức năng 1; ngược lại
            2: đọc n; in balance_after
            3: parse_money mục tiêu; in months_to_reach
            4: đọc số năm; in từng dòng của yearly_table
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao chắc chắn dừng |
|---|---|---|---|
| `balance_after(principal, rate_bp, months)` | `months == 0`: trả gốc | Nhập lãi một tháng vào gốc rồi gọi với `months - 1` | `months` giảm 1 mỗi lần về 0, kể cả khi lãi bằng 0 (gốc không đổi nhưng months vẫn giảm) |
| `months_to_reach(principal, rate_bp, target, months)` | Số dư `>= target`: trả `months` | Gọi với số dư mới và `months + 1` | Nếu lãi một tháng bằng 0 thì báo lỗi ngay, không đệ quy tiếp. Còn lại lãi >= 1 đồng mỗi tháng nên số dư tăng, và `months` bị chặn ở 600 (đến 600 mà chưa đạt thì báo lỗi) |
| `yearly_table(principal, rate_bp, years)` | `years == 0`: list rỗng | Số dư cuối năm đầu (`balance_after` 12 tháng) ghép với bảng của `years - 1` năm còn lại | `years` giảm 1 mỗi lần về 0 |

Kiểm tra lãi bằng 0 đặt sau kiểm tra đạt mục tiêu, nên khách đã đạt mục tiêu vẫn nhận 0 tháng dù lãi suất 0%. Lãi tháng bằng 0 cũng xảy ra khi số dư quá nhỏ so với lãi suất (ví dụ 100.000đ ở mức 0,01%/năm).

## 4. Số tầng của `months_to_reach`

Tối đa 601 tầng gọi (`months` từ 0 đến 600; ở `months = 600` mà chưa đạt thì báo lỗi hoặc trả kết quả, không gọi tiếp). Con số này nhỏ hơn giới hạn mặc định khoảng 1.000 tầng của Python, nên không bị `RecursionError`. Nếu không giới hạn 600 tháng, mục tiêu rất xa (ví dụ gốc 1.000.000đ, mục tiêu 10 tỷ ở 6,5%/năm) có thể cần hàng nghìn tháng và vượt giới hạn đệ quy. Vì vậy chặn ở 600 tháng và báo lỗi `Cần hơn 600 tháng để đạt mục tiêu` giúp chương trình luôn dừng đúng với thông báo thay vì sập.