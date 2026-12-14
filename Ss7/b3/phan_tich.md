# PHÂN TÍCH VÀ THIẾT KẾ: PHARMACITY ORDER CLEANUP CLI

## 1. Phân tích Input / Output và Edge Cases

Mỗi đơn hàng được biểu diễn dưới dạng danh sách 3 phần tử: `[ma_don: str, trang_thai: str, so_tien: int]`.

| Chức năng | Input | Output / Hành vi thường | Xử lý Edge Cases (Bẫy dữ liệu) |
| :--- | :--- | :--- | :--- |
| **1. Xem danh sách** | `orders` (list) | Hiển thị STT, mã đơn, trạng thái, số tiền định dạng dễ đọc. | Danh sách rỗng: thông báo danh sách trống, không lỗi. |
| **2. Nhận đơn** | `ma_don` (str), `so_tien` (str -> int) | Chuẩn hóa `ma_don` in hoa. Thêm `[ma_don, "MOI", so_tien]` vào cuối `orders`. | Mã sai định dạng (không khớp `PC` + 4 chữ số) hoặc số tiền không phải số nguyên dương (`<= 0`, chữ, rỗng): báo lỗi, không thêm, không dừng chương trình. |
| **3. Hủy đơn** | `ma_don` (str) | Chuyển toàn bộ đơn có mã tương ứng đang `"MOI"` thành `"HUY"`. Báo số đơn đã hủy. | Mã không tồn tại hoặc tất cả đơn mang mã đó đều đã `"HUY"`: thông báo không tìm thấy đơn hợp lệ để hủy (0 đơn). |
| **4.1 Bỏ đơn hủy** | `orders` (list) | Dồn đơn `"MOI"` lên đầu, cắt phần thừa. In `Đã bỏ <k> đơn hủy. Còn <n> đơn.` | Danh sách rỗng hoặc toàn đơn `"HUY"`: hoạt động bình thường (`Còn 0 đơn`). 200.000 đơn chạy trong < 0.1s. |
| **4.2 Gộp đơn trùng** | `orders` (list) | Giữ đơn đầu tiên của mỗi nhóm có mã đơn liền kề giống nhau. In `Đã gộp <k> đơn trùng. Còn <n> đơn.` | Chuỗi `A, B, A` không gộp (chỉ xét phần tử liền trước). Danh sách 0 hoặc 1 đơn giữ nguyên. |
| **4.3 Đảo thứ tự** | `orders` (list) | Dùng hai con trỏ `left`, `right` hoán đổi tại chỗ. In `Đã đảo thứ tự danh sách.` | Danh sách 0 hoặc 1 đơn: vòng lặp `left < right` không chạy, giữ nguyên an toàn. |
| **Điều hướng Menu** | Chuỗi nhập từ bàn phím | Thực thi chức năng `1..5` (menu chính) hoặc `1..3` (menu phụ). | Nhập ký tự lạ, số ngoài khoảng, khoảng trắng: in thông báo lựa chọn không hợp lệ và lặp lại menu. |

### Luồng chương trình chính (`main.py`)
```text
BẮT ĐẦU
  Khởi tạo orders = make_orders()
  LẶP VÔ HẠN:
    In menu chính (1-5)
    Đọc choice
    NẾU choice == "1": Gọi hàm hiển thị danh sách
    NẾU choice == "2": Nhập mã đơn -> kiểm tra hợp lệ -> nhập tiền -> kiểm tra nguyên dương -> thêm đơn
    NẾU choice == "3": Nhập mã đơn -> chuẩn hóa -> duyệt cập nhật "MOI" -> "HUY" -> in kết quả
    NẾU choice == "4":
      In menu phụ (1-3)
      Đọc sub_choice
      NẾU sub_choice == "1": k = drop_cancelled(orders) -> in thông báo
      NẾU sub_choice == "2": k = merge_duplicates(orders) -> in thông báo
      NẾU sub_choice == "3": reverse_in_place(orders) -> in thông báo
      NGƯỢC LẠI: In báo lỗi thao tác không hợp lệ
    NẾU choice == "5": THOÁT vòng lặp
    NGƯỢC LẠI: In báo lỗi chức năng không hợp lệ
KẾT THÚC
