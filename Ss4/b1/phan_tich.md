# Phân tích lỗi

1. Ba câu hỏi với `streak_points` của mã hiện tại:
   - Cơ sở: sai. `if n == 1: return 0` trả 0 trong khi chuỗi 1 ngày phải được 100 điểm, và bỏ sót n = 0.
   - Phần ghép: sai. `+ n` cộng n thay vì 100 × n.
   - Tiến về cơ sở: đúng với n >= 1 (n giảm 1 mỗi lần), nhưng n = 0 thì giảm xuống -1, -2, ... không bao giờ gặp cơ sở.

2. Chạy tay `streak_points(3)`:
   - streak_points(3) gọi streak_points(2)
   - streak_points(2) gọi streak_points(1)
   - streak_points(1) trả 0 (cơ sở sai)
   - Quay lên: streak_points(2) = 0 + 2 = 2; streak_points(3) = 2 + 3 = 5.

   Ra 5 vì cơ sở trả 0 thay vì 100 và mỗi tầng chỉ cộng n thay vì 100 × n.

3. `streak_points(0)` gọi tiếp `streak_points(-1)`, rồi -2, -3, ... Điều kiện `n == 1` không bao giờ đúng vì n chỉ giảm xa dần khỏi 1, nên gọi mãi đến `RecursionError`. Sửa: cơ sở là `if n == 0: return 0` (đầu vào hợp lệ nhỏ nhất).

4. Quy định ngày thứ n được 100 × n điểm, nên phần ghép phải là `streak_points(n - 1) + 100 * n`.

5. Ba câu hỏi với `count_digits`:
   - Cơ sở: sai. Số có một chữ số (n < 10) phải trả về **1**, mã cũ trả 0.
   - Phần ghép: đúng. Bỏ chữ số cuối thì ít hơn một chữ số, cộng thêm 1 cho chữ số vừa bỏ.
   - Tiến về cơ sở: đúng. `n // 10` giảm số chữ số đi 1 mỗi lần.

   Do cơ sở thiếu 1 nên mọi kết quả đều thiếu 1.

6. `streak_points(n)` gọi đệ quy n lần (từ n xuống 0, tức n + 1 lời gọi kể cả lời gọi đầu). Mỗi lời gọi làm việc O(1) nên thời gian là O(n).

7. Ba bộ dữ liệu thử:

| Hàm | Đầu vào | Mong đợi |
|---|---|---|
| `streak_points` | 0 (nhỏ nhất) | 0 |
| `streak_points` | 1 | 100 |
| `streak_points` | 3 | 600 |
| `count_digits` | 7 (nhỏ nhất) | 1 |
| `count_digits` | 10 (vừa qua mốc 2 chữ số) | 2 |
| `count_digits` | 1250000 | 7 |