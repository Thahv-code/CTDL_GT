# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 |xem kho | ||danh sách đầu sách|kho rỗng |
| 2 |nhập sách | str|thêm sách thành công | | đã có sách 
| 3 |bán sách |str |bans sachs thanh coong |ban sach khong thanh cong|
| 4 | top 3| hiển thị 3 đầu sách bán chạy nhất |Kho dưới 3 đầu sách: In toàn bộ sách hiện có, không lỗi. |
| Menu |int  |cho nười dùng cho từ 1 - 5 | thoong baos loi |

## 2. Luồng chương trình
nguoi dung chon tu 1 -5 
1 xem toan bo danh sach
2 nhap sach vao kho : kiểm trang sách đã có chưa nếu chưa thêm thành công nếu có hiển thị thông báo
3 bán sách : nhập mã sách : kiểm tra xem có đầu sách hay không nếu có bán thành công nếu không thông báo lỗi
4 hieent thị top 3 đầu sách bán chạy , 

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ
Không sắp xếp thẳng trên books (books.sort()):*Vì sẽ làm xáo trộn vĩnh viễn thứ tự nhập kho gốc khi hiển thị ở Chức năng 1 và phá vỡ thứ tự tương đối ban đầu giữa các đầu sách có cùng số tồn.
- Cách làm & Bộ nhớ phụ:Dùng sorted(books, key=lambda x: x[2], reverse=True)[:3]. Thuật toán Timsort có tính ổn định (stable)nên giữ nguyên thứ tự gốc khi bằng tồn. Hàm sorted() tạo bản sao nông gồm $n$ tham chiếu nên tốn O(n) bộ nhớ phụ.

## 4. Big-O
| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho sách | O(n) | Duyệt qua toàn bộ $n$ đầu sách để in và cộng dồn tổng cuốn, tổng tiền. |
| 2. Nhập sách | O(n) | Tìm kiếm tuyến tính ma_sach qua tối đa n phần tử; cập nhật hoặc .append() tốn $O(1)$. |
| 3. Bán sách | O(n) | Tìm kiếm tuyến tính ma_sach qua tối đa n phần tử; kiểm tra và trừ tồn tốn O(1). |
| 4. Top 3 tồn nhiều nhất | O(n \log n) | Sắp xếp $n$ phần tử bằng sorted() (Timsort) tốn O(n \log n), cắt [:3] tốn O(1). |