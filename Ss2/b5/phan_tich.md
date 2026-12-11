# Phân tích lỗi

1. Dòng `result = products[0]["code"]` gán sẵn mã sản phẩm đầu tiên làm kết quả. Gian hàng đủ hàng không có lượt nào ghi đè nên vẫn trả về `SP01`. Với gian hàng rỗng, `products[0]` không tồn tại nên báo `IndexError`.

2. Bảng chạy tay trên gian hàng 6 sản phẩm (result ban đầu là `SP01`):

| Lượt | checked | code | stock | result |
|---|---|---|---|---|
| 1 | 1 | SP01 | 12 | SP01 |
| 2 | 2 | SP02 | 0 | SP02 |
| 3 | 3 | SP03 | 5 | SP02 |
| 4 | 4 | SP04 | -2 | SP02 |
| 5 | 5 | SP05 | 30 | SP02 |
| 6 | 6 | SP06 | 0 | SP06 |

Kết quả cuối là `SP06` vì vòng lặp không dừng, gặp sản phẩm hết hàng cuối cùng thì ghi đè lên kết quả cũ.

3. `p["stock"] == 0` bỏ sót tồn kho âm (bán vượt). Điều kiện đúng: `p["stock"] <= 0`.

4. Dùng `return p["code"], checked` ngay trong vòng lặp khi gặp sản phẩm hết hàng. Nếu chạy hết mà không gặp thì `return None, checked`.

5. Với n sản phẩm: tốt nhất xét 1 sản phẩm (hết hàng ở đầu), O(1); xấu nhất xét n sản phẩm (hết hàng ở cuối hoặc không có), O(n). Độ phức tạp của hàm nói theo trường hợp xấu nhất, O(n), vì đó là mức tối đa đảm bảo cho mọi dữ liệu.

6. Mã hiện tại luôn xét n sản phẩm. Với 3.000 gian hàng x 1.000 sản phẩm: khoảng 3.000.000 sản phẩm. Mã đã sửa với hết hàng ở đầu trang: khoảng 3.000 sản phẩm (mỗi gian hàng 1).