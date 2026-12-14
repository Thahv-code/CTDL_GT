# Phân tích lỗi: nhật ký chuyến đi và mô phỏng mảng động

## 1. Các lần mở rộng khi mô phỏng 10 lần append

| Lần append thứ | size trước khi ghi | capacity cũ → mới | Số tham chiếu phải chép |
|---|---|---|---|
| 2 | 1 | 1 → 2 | 1 |
| 3 | 2 | 2 → 4 | 2 |
| 5 | 4 | 4 → 8 | 4 |
| 9 | 8 | 8 → 16 | 8 |

Tổng: 1 + 2 + 4 + 8 = 15 tham chiếu. Các lần append còn lại (1, 4, 6, 7, 8, 10) còn chỗ trống nên không chép.

Dòng đếm sai: `copies += 1`. Khi mở rộng phải chép **mọi tham chiếu đang có**, tức `size` tham chiếu, nên phải là `copies += size`. Mã cũ chỉ cộng 1 mỗi lần mở rộng, ra 4 thay vì 15 cho 10 lần append.

## 2. Tổng số tham chiếu đã chép với n = 2^k; O(1) khấu hao

Với n = 2^k, các lần mở rộng chép 1, 2, 4, ..., 2^(k-1) tham chiếu. Tổng = 2^k - 1 = n - 1. Ví dụ n = 1000 (capacity cuối 1024) chép 1 + 2 + ... + 512 = 1023.

Tổng chi phí chép cho n lần append chỉ khoảng n (không phải n²), nên chia đều cho n lần append thì mỗi lần append tốn trung bình khoảng 1 lần chép, tức O(1) khấu hao. Một vài lần append riêng lẻ tốn nhiều (lúc mở rộng) nhưng được bù bởi nhiều lần append rẻ.

## 3. Chi phí của log = log + [event]

Ở lần thứ i, `log + [event]` tạo list mới và chép toàn bộ i - 1 tham chiếu hiện có (cộng thêm phần tử mới). Tổng cho n sự kiện: 0 + 1 + 2 + ... + (n - 1) = n(n - 1)/2. Với n = 100.000: khoảng 5 tỷ lần chép (4.999.950.000). Big-O thời gian: O(n²). Sửa: dùng `log.append(event)`, O(1) khấu hao mỗi lần, tổng O(n).

## 4. Thời gian đo được

Đo `build_log` của mã cũ:

| Số sự kiện | Thời gian (giây) |
|---|---|
| 5.000 | 0,031 |
| 10.000 | 0,13 |
| 20.000 | 0,51 |

Phiên bản Python và máy đo: Python 3.13.18, Linux (môi trường cloud); số đo có thể khác trên máy bạn.

Khi n gấp đôi, thời gian tăng khoảng 4 lần (0,031 → 0,13 → 0,51), đúng với O(n²). Sau khi sửa bằng `append`, 100.000 sự kiện chỉ khoảng 0,002 giây.

## 5. sys.getsizeof đo phần nào

`sys.getsizeof(log)` chỉ đo phần list: phần đầu đối tượng list và vùng chứa các tham chiếu (mỗi tham chiếu 8 byte). Nó không tính các đối tượng mà list trỏ tới. Vì vậy list chứa một bản ghi 1.000 ký tự vẫn chỉ khoảng vài chục byte (một tham chiếu cộng phần đầu list), trong khi chuỗi 1.000 ký tự tự nó chiếm hơn 1.000 byte. Sửa `log_bytes`: lấy `sys.getsizeof(log)` rồi cộng `sys.getsizeof(record)` của từng bản ghi.

## 6. Bộ dữ liệu thử

| Hàm | Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|---|
| `simulate_append` | n = 5 | (8, 7) | (8, 7) (mã cũ: (8, 3)) |
| `simulate_append` | n = 0 | (1, 0) | (1, 0) |
| `simulate_append` | n = 1000 | (1024, 1023) | (1024, 1023) (mã cũ: (1024, 10)) |
| `log_bytes` | `[]` | `sys.getsizeof([])` | Đúng |
| `log_bytes` | `["GB2001 " + "x" * 1000]` | `getsizeof(list)` + `getsizeof(chuỗi)`, lớn hơn 1.000 | Đúng (mã cũ: chỉ phần list, nhỏ) |