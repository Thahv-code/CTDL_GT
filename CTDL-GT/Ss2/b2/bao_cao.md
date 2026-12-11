# Phân tích lỗi

1. `total_revenue` với n đơn: `total = 0` chạy 1 lần, `total += ... chạy n lần, return chạy 1 lần. Tổng n + 2 bước. Mã cũ chỉ đếm được dòng return.
2. `steps += 1` ngoài vòng lặp chỉ chạy 1 lần dù n là 10 hay 1.000. Phải đặt trong thân vòng lặp.
3. `count_big_orders`: dòng `if` chạy n lần, `count += 1` chạy k lần. f(n, k) = n + k + 2.
4. Với n = 1.000: nhỏ nhất 1.002 bước (k = 0, không có đơn lớn), lớn nhất 2.002 bước (k = 1.000, mọi đơn đều lớn).
5. Đơn 500.000đ là đơn lớn. Điều kiện `>` sai, phải là `>=`.
6. O(n + 2) và O(2n + 2) đều rút gọn thành O(n). Big-O bỏ hằng số và hệ số, chỉ giữ tốc độ tăng theo n; cả hai hàm đều tăng tuyến tính.
7. Từ 1.000 lên 10.000 đơn, số bước tăng khoảng 10 lần (1.002 lên 10.002).