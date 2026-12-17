# Phân tích lỗi: Nút "Quay lại" và "Tiến tới" trên ứng dụng Tiki (`ProductBrowser`)

## 1. Chạy tay kịch bản với mã hiện tại

| Bước | Thao tác | `_current` sau thao tác | Ngăn `_back` (đáy -> đỉnh) | Ngăn `_forward` (đáy -> đỉnh) |
|---|---|---|---|---|
| 0 | Khởi tạo `"Trang chủ"` | `Trang chủ` | `[]` | `[]` |
| 1 | `visit("Điện thoại")` | `Điện thoại` | `[Trang chủ]` | `[]` |
| 2 | `visit("iPhone 15")` | `iPhone 15` | `[Trang chủ, Điện thoại]` | `[]` |
| 3 | `visit("Ốp lưng")` | `Ốp lưng` | `[Trang chủ, Điện thoại, iPhone 15]` | `[]` |
| 4 | `back()` (lần 1) | `iPhone 15` | `[Trang chủ, Điện thoại]` | `[Ốp lưng]` |
| 5 | `back()` (lần 2) | `Điện thoại` | `[Trang chủ]` | `[Ốp lưng, iPhone 15]` |
| 6 | `forward()` | `iPhone 15` | `[Trang chủ]` *(thiếu `Điện thoại`)* | `[Ốp lưng]` |
| 7 | `back()` | `Trang chủ` *(sai)* | `[]` | `[Ốp lưng, iPhone 15]` |
| 8 | `visit("Sạc dự phòng")` | `Sạc dự phòng` | `[Trang chủ]` | `[Ốp lưng, iPhone 15]` *(chưa bị xóa)* |
| 9 | `forward()` | `iPhone 15` *(sai)* | `[Trang chủ]` | `[Ốp lưng]` |
| 10 | `back()` (4 lần) | Gặp lỗi `IndexError` | `[]` (rỗng) | ... |

- **Dòng thứ tư (`Quay lại: Trang chủ`) sai vì đâu?** Ở bước 6 (`forward()`), mã lỗi chỉ lấy `iPhone 15` từ `_forward` ra gán cho `_current`, mà **quên cất trang đang xem (`Điện thoại`) vào `_back`**. Do đó ở bước 7 (`back()`), đỉnh của `_back` chỉ còn `Trang chủ` thay vì `Điện thoại`.

## 2. Sửa `forward()` và chạy tay lại dòng thứ tư
- **Cách sửa:** Trước khi lấy trang từ `_forward`, thêm dòng `self._back.append(self._current)`.

      def forward(self):
          if self._forward:
              self._back.append(self._current)
              self._current = self._forward.pop()
          return self._current

- **Chạy tay lại từ bước 6:**
  - Bước 6 (`forward()`): Cất `Điện thoại` vào `_back` -> `_back = [Trang chủ, Điện thoại]`, lấy `iPhone 15` từ `_forward` -> `_current = iPhone 15`, `_forward = [Ốp lưng]`.
  - Bước 7 (`back()`): Cất `iPhone 15` vào `_forward` -> `_forward = [Ốp lưng, iPhone 15]`, lấy đỉnh `_back` là `Điện thoại` -> `_current = Điện thoại`. In đúng: **`Quay lại: Điện thoại`**.

## 3. Vì sao mở trang mới rồi vẫn tiến tới được? Cách sửa `visit()`
- **Nguyên nhân:** Hàm `visit(page)` hiện tại chỉ cất `_current` vào `_back` và đổi `_current = page`, nhưng **không xóa sạch ngăn `_forward`**. Khi người dùng rẽ sang nhánh sản phẩm mới (`"Sạc dự phòng"`), các trang cũ (`Ốp lưng`, `iPhone 15`) vẫn nằm nguyên trong `_forward`.
- **Cách sửa:** Thêm `self._forward.clear()` trong `visit(page)`.

      def visit(self, page):
          self._back.append(self._current)
          self._current = page
          self._forward.clear()

## 4. Vì sao quay lại ở Trang chủ báo lỗi? Cách sửa `back()`
- **Nguyên nhân:** Khi đang ở `Trang chủ`, ngăn `_back` đã rỗng (`[]`). Hàm `back()` không kiểm tra trước mà vẫn đẩy `Trang chủ` vào `_forward` rồi gọi `self._back.pop()`, làm Python ném ra `IndexError: pop from empty list`.
- **Cách sửa:** Kiểm tra `if self._back:` trước khi thao tác; nếu rỗng thì giữ nguyên `_current` và trả về luôn.

      def back(self):
          if self._back:
              self._forward.append(self._current)
              self._current = self._back.pop()
          return self._current

## 5. So sánh `ProductBrowser` với `DescriptionEditor` (bài hoàn tác/làm lại)

| `ProductBrowser` (Tiki) | `DescriptionEditor` (Soạn thảo) | Ý nghĩa chung (2 ngăn xếp) |
|---|---|---|
| `visit(page)` | `type()` / `write()` / `edit()` | Thao tác mới: cất trạng thái cũ vào ngăn lùi và xóa sạch ngăn tiến. |
| `back()` | `undo()` (Hoàn tác) | Cất trạng thái hiện tại vào ngăn tiến, lấy đỉnh ngăn lùi ra. |
| `forward()` | `redo()` (Làm lại) | Cất trạng thái hiện tại vào ngăn lùi, lấy đỉnh ngăn tiến ra. |
| `current()` | `text()` / `get_content()` | Đọc trạng thái hiện tại. |
| `_back` | `_undo_stack` | Ngăn xếp lưu lịch sử để quay lại. |
| `_forward` | `_redo_stack` | Ngăn xếp lưu các bước vừa lùi để tiến tới lại. |

## 6. Bốn bộ dữ liệu thử và kết quả mong đợi

| Bộ dữ liệu thử | Chuỗi thao tác | Kết quả mong đợi |
|---|---|---|
| **1. Quay lại khi chưa mở trang nào** | Khởi tạo `Trang chủ` -> gọi `back()` | Trả về `"Trang chủ"`, không lỗi; `_back = []`, `_forward = []`. |
| **2. Tiến tới khi chưa quay lại** | `Trang chủ` -> `visit("A")` -> gọi `forward()` | Trả về `"A"`, không lỗi; `_back = ["Trang chủ"]`, `_forward = []`. |
| **3. Quay lại hết rồi tiến tới hết** | `Trang chủ` -> `visit("A")` -> `visit("B")` -> `back()` 2 lần -> `forward()` 2 lần | Quay lại hết về `"Trang chủ"`; tiến tới hết quay đúng về `"B"`. |
| **4. Mở trang mới xen giữa** | `Trang chủ` -> `visit("A")` -> `visit("B")` -> `back()` (ở `"A"`) -> `visit("C")` -> `forward()` | `forward()` vẫn ở nguyên `"C"` (vì `"B"` đã bị xóa khỏi `_forward`). |

## 7. Độ phức tạp thời gian (Big-O) của các phương thức

- **`visit(page)`:** **$O(k)$** trong trường hợp xấu nhất (với $k$ là số phần tử đang nằm trong `_forward` khi gọi `self._forward.clear()` để giải phóng tham chiếu), còn `append` và gán biến là $O(1)$. Nếu tính khấu hao trên cả chuỗi $n$ thao tác, tổng chi phí xóa `_forward` không vượt quá tổng số lần thêm vào `_forward`, nên chi phí trung bình (amortized) của `visit` là **$O(1)$**.
- **`back()`:** **$O(1)$** (kiểm tra rỗng, `append` và `pop` ở cuối list Python đều là $O(1)$).
- **`forward()`:** **$O(1)$** (kiểm tra rỗng, `append` và `pop` ở cuối list Python đều là $O(1)$).
