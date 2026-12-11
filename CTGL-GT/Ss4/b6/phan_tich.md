# Phân tích lỗi

1. `largest([])` bỏ qua cơ sở `len == 1` (0 khác 1) rồi truy cập `transactions[0]` trên list rỗng nên báo `IndexError`. Sửa: thêm cơ sở `if len(transactions) == 0: return None` đứng trước cơ sở `len == 1`, giữ nguyên cơ sở một phần tử.

2. Cây lời gọi của mã hiện tại:

```
[1, 2, 3]  tăng dần: 1 > largest([2,3])? sai, nên gọi largest([2,3]) lần nữa
largest([1,2,3])
├── largest([2,3])
│   ├── largest([3])
│   └── largest([3])
└── largest([2,3])
    ├── largest([3])
    └── largest([3])
```

   Tăng dần [1, 2, 3]: **7** lời gọi.

```
[3, 2, 1]  giảm dần: 3 > largest([2,1])? đúng, không gọi lần hai
largest([3,2,1]) -> largest([2,1]) -> largest([1])
```

   Giảm dần [3, 2, 1]: **3** lời gọi.

3. Số lời gọi của mã hiện tại (đo bằng biến đếm toàn cục):

| n | Tăng dần | Giảm dần |
|---|---|---|
| 10 | 1.023 | 10 |
| 15 | 32.767 | 15 |
| 20 | 1.048.575 | 20 |

   Tăng dần: phần tử đầu luôn nhỏ hơn kết quả của phần còn lại, nên điều kiện `>` sai và gọi lần hai, số lời gọi nhân đôi mỗi tầng: 2^n - 1. Giảm dần: phần tử đầu luôn lớn nhất, điều kiện đúng ngay nên chỉ gọi một lần: n lời gọi. 30 giao dịch tăng dần là khoảng 2^30 (hơn một tỷ) lời gọi nên đứng yên.

4. Sửa: gọi đệ quy một lần, lưu vào biến `rest_largest` rồi so sánh và dùng lại biến này. List dài n cần n lời gọi (n >= 1; list rỗng cần 1). Thời gian O(n) lời gọi.

5. Lát cắt `transactions[1:]` ở các lời gọi có độ dài n - 1, n - 2, ..., 1. Tổng số phần tử sao chép là (n - 1) + (n - 2) + ... + 1 = n(n - 1)/2, tức O(n²). Khi n chỉ vài trăm (ví dụ 300): khoảng 45.000 phần tử, rất nhỏ nên không ảnh hưởng đáng kể.

6. Bốn bộ dữ liệu thử:

| Đầu vào | Mong đợi |
|---|---|
| `[]` | None |
| `[75000]` | 75000 |
| `[10000, 20000, ..., 300000]` (30 giao dịch tăng dần) | 300000 |
| `[100, 500, 500, 200]` (hai giao dịch bằng nhau và lớn nhất) | 500 |