# Phân tích lỗi

1. Dòng `prices.sort(reverse=True)` sắp xếp tại chỗ nên làm đổi thứ tự niêm yết. Sửa: `return sorted(prices, reverse=True)[:k]` (sorted tạo bản sao). Bộ nhớ phụ là O(n) vì bản sao có n phần tử.

2. `ranked = prices.sort(reverse=True)` làm `ranked` bằng `None` (sort trả về None), nên `ranked[:k]` báo `TypeError`. Ngoài ra `prices` vẫn đã bị sắp lại.

3. `copy = prices[:]` tạo thêm 100.000 phần tử với gian hàng 100.000 sản phẩm. Không cần bản sao vì hàm chỉ đọc. Bộ nhớ phụ trước: O(n); sau khi bỏ: O(1).

4. `average_price([])` chia cho `len([])` = 0 nên báo `ZeroDivisionError`. Sửa: `if not prices: return None` trước khi tính.

5. Sau `discounted = prices`, hai tên cùng trỏ đến một list, không phải hai list khác nhau. Lệnh `discounted[i] = ...` trong vòng lặp ghi thẳng vào list niêm yết nên làm giảm giá.

6. Sửa: `return min(prices) * (100 - percent) // 100`. Giảm cùng một tỷ lệ cho mọi giá thì giá thấp nhất sau giảm chính là giá thấp nhất ban đầu sau giảm, nên chỉ cần tính cho một giá, không cần list giá sau giảm.
