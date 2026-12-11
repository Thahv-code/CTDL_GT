# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | Mỗi đơn một dòng| Danh sách rỗng: Danh sách đơn đang trống. |
| 2 | Mã, người nhận, quận, tiền thu hộ (4 chuỗi) | Đã thêm đơn. Hiện có <n> đơn.| Lỗi: Mã đơn không được để trống, Lỗi: Mã đơn đã tồn tại, Lỗi: Người nhận không được để trống, |
| 3 | Mã đơn (chuỗi) | Tìm thấy: <đơn> (đã so sánh <k> mã). | Mã không có: Không tìm thấy đơn <MÃ> (đã so sánh <n> mã).; gh1003 vẫn tìm thấy GH1003 |
| 4 | Tên quận (chuỗi) | Quận <tên> có <k> đơn. | Tên trống: Lỗi: Quận không được để trống |
| Menu | Lựa chọn (chuỗi) | Gọi chức năng 1-4; 5 in Đã lưu ca làm việc. Tạm biệt! rồi dừng | abc, 7, 2.5, Enter trống: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. rồi hỏi lại |

## 2. Luồng chương trình

orders = make_orders()
lặp mãi:
    in menu
    đọc lựa chọn, bỏ khoảng trắng hai đầu
    1: in danh sách + tổng
    2: hỏi 4 trường; add_order; nếu ValueError thì in "Lỗi: ..."
    3: hỏi mã; find_order; in kết quả + số lần so sánh
    4: hỏi quận; nếu trống in lỗi, ngược lại count_by_district
    5: in lời chào, thoát vòng lặp
    khác: in "Lựa chọn không hợp lệ ..." rồi lặp lại

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 | 1 |
| Mã ở cuối | 5 | n  |
| Mã không có | 5 | n  |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách và tổng | O(n) | Duyệt qua n đơn một lần để in và cộng tiền |
| 2. Thêm đơn | O(n) | Duyệt n đơn để kiểm tra trùng mã; append cuối list là O(1) |
| 3. Tra cứu theo mã | O(n) | Xấu nhất so sánh n mã (tốt nhất O(1)) |
| 4. Đếm theo quận | O(n) | Duyệt qua n đơn một lần |