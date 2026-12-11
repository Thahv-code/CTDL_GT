# Phân tích lỗi

1. Chạy tay `months_to_goal(1000000, 5000000, 800000)` của mã hiện tại:

| Tầng | Số dư | `balance == goal`? | Trả về |
|---|---|---|---|
| 1 | 1.000.000 | không | None |
| 2 | 1.800.000 | không | None |
| 3 | 2.600.000 | không | None |
| 4 | 3.400.000 | không | None |
| 5 | 4.200.000 | không | None |
| 6 | 5.000.000 | có | 0 |

   Tầng 5 gọi tầng 6 được 0 rồi tính `0 + 1`, nhưng dòng đó thiếu `return` nên tầng 5 trả `None`. Tầng 4 tính `None + 1` nên báo `TypeError`. Mọi tầng ở bước đệ quy đều quên `return`.

2. Với số dư 0, mục tiêu 1.000.000, góp 300.000: số dư lần lượt 0, 300.000, 600.000, 900.000, 1.200.000, ... không bao giờ bằng 1.000.000, nên `balance == goal` không bao giờ đúng và hàm gọi mãi đến `RecursionError`. Sửa cơ sở thành `balance >= goal` (cũng xử lý số dư vượt mục tiêu).

3. Với mức góp 0đ, số dư không đổi nên không tiến về cơ sở. Phải kiểm tra `monthly <= 0` trả `None`, đặt **sau** cơ sở `balance >= goal` (đã đủ tiền thì vẫn là 0 tháng dù góp 0đ) và **trước** lời gọi đệ quy hoặc vòng lặp.

4. Mục tiêu 100 triệu góp 50.000đ/tháng cần 2.000 tháng, tức khoảng 2.001 tầng đệ quy, vượt giới hạn mặc định của Python (khoảng 1.000 tầng), nên vẫn báo `RecursionError` dù ba lỗi trên đã sửa.

5. Bản vòng lặp:

```python
if balance >= goal:
    return 0
if monthly <= 0:
    return None
months = 0
while balance < goal:
    balance += monthly
    months += 1
return months
```

   Với n tháng: đệ quy dùng O(n) bộ nhớ (n khung trên call stack), vòng lặp chỉ dùng O(1) (hai biến). Thời gian cả hai đều O(n).

6. Không nên dùng `sys.setrecursionlimit(100000)` vì mỗi tầng vẫn chiếm bộ nhớ trên call stack (O(n)). Đặt giới hạn quá cao có thể làm tràn stack của tiến trình, khiến Python bị đóng đột ngột (crash) thay vì báo lỗi, và chỉ dời giới hạn chứ không giải quyết gốc. Vòng lặp O(1) không có giới hạn này.

7. Bốn bộ dữ liệu thử:

| Đầu vào (số dư, mục tiêu, góp) | Mong đợi |
|---|---|
| (6.000.000, 5.000.000, 800.000): số dư vượt mục tiêu | 0 |
| (0, 1.000.000, 300.000): góp vượt ở tháng cuối | 4 |
| (1.000.000, 5.000.000, 0): góp 0đ | None |
| (0, 20.000.000, 1.000): cần 20.000 tháng | 20000 |