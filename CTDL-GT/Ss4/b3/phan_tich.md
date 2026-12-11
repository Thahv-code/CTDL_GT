# Phân tích lỗi

1. Chạy tay `reverse_code("ABC")` của mã hiện tại (`code[0] + reverse_code(code[1:])`):
   - reverse_code("ABC") gọi reverse_code("BC")
   - reverse_code("BC") gọi reverse_code("C")
   - reverse_code("C") gọi reverse_code("") và trả "" (cơ sở)
   - Quay lên: "C" -> "C" + "" = "C"; "BC" -> "B" + "C" = "BC"; "ABC" -> "A" + "BC" = "ABC".

   Kết quả không đổi vì ký tự đầu được đặt ở **đầu**, đúng thứ tự cũ. Sửa: đặt ký tự đầu vào **cuối**: `reverse_code(code[1:]) + code[0]`.

2. Chạy tay `is_symmetric("7887")`:
   - is_symmetric("7887"): 7 == 7, gọi is_symmetric("88")
   - is_symmetric("88"): 8 == 8, gọi is_symmetric("")
   - is_symmetric(""): `len("") == 1` sai, rồi `code[0]` trên chuỗi rỗng gây `IndexError`.

   Chuỗi độ dài chẵn rút về chuỗi rỗng, mà cơ sở chỉ bắt độ dài 1.

3. `"121"` đúng vì rút về "2" (độ dài 1) và gặp cơ sở. Mọi mã độ dài lẻ đều rút về độ dài 1 nên không lỗi. Mã lẻ không đối xứng `"12345"`: 1 != 5 nên trả False ngay, đúng.

4. Sửa cơ sở thành `if len(code) <= 1: return True`. Kiểm tra: `""` là True, `"11"` là True (1 == 1, rút về ""), `"12"` là False (1 != 2).

5. Ba câu hỏi sau khi sửa:

| Hàm | Cơ sở | Phần ghép | Tiến về cơ sở |
|---|---|---|---|
| `reverse_code` | Đúng: chuỗi rỗng trả "" | Đúng: đảo phần còn lại rồi đặt `code[0]` vào cuối | Đúng: `code[1:]` ngắn đi 1 ký tự |
| `is_symmetric` | Đúng: độ dài 0 hoặc 1 trả True | Đúng: đầu bằng cuối thì kết quả bằng kết quả của phần giữa | Đúng: `code[1:-1]` ngắn đi 2 ký tự, về độ dài 0 hoặc 1 |

6. Mã dài k ký tự: `reverse_code` gọi k + 1 lời gọi (k lần đệ quy rồi cơ sở), O(k). `is_symmetric` gọi tối đa khoảng k/2 + 1 lời gọi, O(k). Mã 5.000 ký tự: `reverse_code` cần độ sâu đệ quy khoảng 5.000, vượt giới hạn mặc định của Python (khoảng 1.000) nên báo `RecursionError`; `is_symmetric` sâu khoảng 2.500, cũng vượt. Với mã thực tế dài tối đa 20 ký tự thì không vấn đề.

7. Bốn bộ dữ liệu thử cho `is_symmetric`:

| Mã | Loại | Mong đợi | Mã cũ | Sau khi sửa |
|---|---|---|---|---|
| `12321` | đối xứng, độ dài lẻ | True | True | True |
| `7887` | đối xứng, độ dài chẵn | True | IndexError | True |
| `123421` | không đối xứng, chỉ khác ở giữa | False | False | False |
| `""` | rỗng | True | IndexError | True |