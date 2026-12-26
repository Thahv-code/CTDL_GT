# PHÂN TÍCH VÀ THIẾT KẾ – AN KHANG PRESCRIPTION CLI

## 1. Cấu trúc dữ liệu

Sổ đơn `book` gồm ba khóa:

```python
book = {
    "orders": {
        "DT0001": {"phone": "0912345678", "items": [("PARA", 2), ("VITC", 1)]},
        ...
    },
    "by_phone": {
        "0912345678": ["DT0001", "DT0003"],
        ...
    },
    "next": 4,  # số thứ tự dùng để cấp mã đơn kế tiếp
}
```

- `orders`: dict **đơn theo mã** — khóa là mã đơn `DTxxxx`, giá trị là số điện thoại khách và danh sách `(mã thuốc, số lượng)` theo đúng thứ tự nhập.
- `by_phone`: dict **mã đơn theo khách** — khóa là số điện thoại đã chuẩn hóa (bỏ khoảng trắng), giá trị là list mã đơn của khách theo thứ tự tạo. Dùng `setdefault(phone, []).append(order_code)` khi thêm đơn.
- `next`: số nguyên bắt đầu từ `1`; mã đơn được sinh từ `next` rồi mới tăng.

## 2. Input / Output từng chức năng và từng bẫy

### 2.1. Hàm nghiệp vụ trong `don_thuoc.py`

| Hàm | Input | Output hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| `normalize_phone(phone_text)` | Chuỗi số điện thoại (có thể có khoảng trắng) | Chuỗi 10 chữ số bắt đầu bằng `0`, đã bỏ khoảng trắng; ví dụ `"0912 345 678"` → `"0912345678"` | `ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")` khi không đủ 10 chữ số, không bắt đầu bằng 0 hoặc có ký tự không phải chữ số |
| `parse_items(text)` | Chuỗi các dòng thuốc cách nhau dấu phẩy | List `(MÃ, số lượng)` theo thứ tự nhập; mã viết hoa; ví dụ `" para x2,vitc X1 "` → `[("PARA", 2), ("VITC", 1)]` | `ValueError("Dòng thuốc sai dạng: <phần sai>")` khi thiếu `x`, số lượng 0/11, mã ngắn hơn 2 hoặc dài hơn 8, ký tự lạ, dòng rỗng giữa hai dấu phẩy. `ValueError("Thuốc lặp trong đơn: <MÃ>")` khi một thuốc xuất hiện lần thứ hai (so sánh không phân biệt hoa thường) |
| `add_order(book, phone_text, items_text)` | Sổ `book`, số điện thoại, chuỗi thuốc | Mã đơn mới `DTxxxx`; thêm đơn vào `orders`, thêm mã đơn vào `by_phone`, tăng `next`; ví dụ trả `"DT0004"` | `ValueError` của `normalize_phone` hoặc `parse_items`. Khi lỗi, `orders`, `by_phone`, `next` đều **không đổi** (bẫy 3) |
| `orders_of(book, phone_text)` | Sổ `book`, số điện thoại | List mã đơn của khách theo thứ tự tạo (bản sao); ví dụ `"0912 345 678"` → `["DT0001", "DT0003"]` | `ValueError("Khách <số> chưa có đơn")` khi khách chưa từng có đơn hoặc đã hủy hết đơn (bẫy 4) |
| `top_medicine(book, phone_text)` | Sổ `book`, số điện thoại | `(mã thuốc, tổng số lượng)` lớn nhất, cộng qua mọi đơn của khách; hòa thì chọn thuốc xuất hiện trước; ví dụ `"0912345678"` → `("VITC", 4)` | `ValueError("Khách <số> chưa có đơn")` nếu khách không có đơn; `ValueError` số điện thoại sai định dạng |
| `cancel_order(book, order_text)` | Sổ `book`, mã đơn (chấp nhận chữ thường và khoảng trắng) | Xóa đơn khỏi `orders`, xóa mã đơn khỏi list của khách trong `by_phone` (nếu khách hết đơn thì xóa khóa khỏi `by_phone`); trả số điện thoại của đơn; ví dụ `" dt0003 "` → `"0912345678"` | `ValueError("Không có đơn <MÃ>")` khi mã không tồn tại hoặc đã hủy trước đó (bẫy 4) |

### 2.2. Chương trình menu `main.py`

| Chức năng | Input | Output khi thành công | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Tạo đơn | Lựa chọn `1`; số điện thoại; chuỗi thuốc | `Đã tạo đơn DTxxxx.` | `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; `Lỗi: Dòng thuốc sai dạng: <phần sai>`; `Lỗi: Thuốc lặp trong đơn: <MÃ>` |
| 2. Tra cứu theo khách → 1 | Lựa chọn `2`; số điện thoại; lựa chọn `1` | `Các đơn: DT0001, DT0003` | `Lỗi: Khách <số> chưa có đơn`; `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0` |
| 2. Tra cứu theo khách → 2 | Lựa chọn `2`; số điện thoại; lựa chọn `2` | `Mua nhiều nhất: VITC (4)` | `Lỗi: Khách <số> chưa có đơn`; lỗi số điện thoại |
| 2. Tra cứu theo khách → lựa chọn khác | Lựa chọn `2`; số điện thoại; lựa chọn không phải `1`/`2` | — | `Lựa chọn không hợp lệ.` |
| 3. Hủy đơn | Lựa chọn `3`; mã đơn | `Đã hủy đơn của khách 0912345678.` | `Lỗi: Không có đơn DT0009` |
| 4. Thoát | Lựa chọn `4` | `Đang lưu 3 đơn. Tạm biệt!` rồi kết thúc | — |
| Lựa chọn menu chính khác `1`–`4` | Ví dụ `5` | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi in lại menu |

### 2.3. Các bẫy dữ liệu

- **Bẫy 1 — thuốc lặp khác kiểu:** `parse_items("PARA x1, VITC x2, para x3")` chuẩn hóa từng mã bằng `.upper()` rồi kiểm tra trong `set`; `para` thành `PARA`, đã có trong `seen` nên báo `Thuốc lặp trong đơn: PARA`. Đơn không được tạo, `next` không tăng.
- **Bẫy 2 — dòng thuốc sai dạng:** mỗi phần sau khi tách bởi `,` được `strip()` rồi so với mẫu `^([A-Za-z0-9]{2,8})\s+[xX]\s*([1-9]|10)$` (bắt buộc có khoảng trắng trước chữ `x` để `"AMOX 2"` không bị hiểu nhầm thành mã `AMO` + `X` + số lượng `2`). Các trường hợp `PARA`, `PARA x0`, `PARA x11`, `P x1`, `PARA x`, `PA-RA x1`, `AMOX 2`, dòng rỗng giữa hai dấu phẩy đều không khớp và báo `Dòng thuốc sai dạng: <phần sai>`.
- **Bẫy 3 — mã đơn liên tục:** trong `add_order`, `normalize_phone` và `parse_items` chạy xong mới sinh mã và tăng `next`; đơn lỗi không chiếm mã. Ví dụ sau `DT0003`, thêm đơn lỗi vẫn giữ `next = 4`; đơn hợp lệ kế tiếp nhận `DT0004`.
- **Bẫy 4 — hủy hết đơn của khách:** khi hủy đơn cuối cùng, mã đơn bị xóa khỏi `by_phone[phone]`; list rỗng nên khóa điện thoại bị xóa khỏi `by_phone`. Tra cứu khách đó báo `Khách <số> chưa có đơn`; hủy lại mã đã hủy báo `Không có đơn <MÃ>`.
- **Bẫy 5 — chuỗi nhà thuốc:** `by_phone` là dict tra trực tiếp theo số điện thoại, không duyệt `orders`. 30.000 đơn của 3.000 khách và 3.000 lần tra chỉ mất thời gian tỉ lệ với số đơn của từng khách, không phụ thuộc tổng số đơn toàn chuỗi.

## 3. Luồng chương trình

### 3.1. Menu chính (`main.py`)

```
book = make_book()
lặp mãi:
    show_menu()
    choice = nhập "Chọn chức năng (1-4): ", bỏ khoảng trắng
    nếu choice == "1":
        phone = nhập "Số điện thoại: "
        items = nhập "Thuốc: "
        thử: mã = add_order(book, phone, items)
             in "Đã tạo đơn <mã>."
        lỗi ValueError e: in "Lỗi: <e>"
    nếu choice == "2":
        phone = nhập "Số điện thoại: "
        in "1. Danh sách đơn  2. Thuốc mua nhiều nhất"
        sub = nhập "Chọn: ", bỏ khoảng trắng
        nếu sub == "1":
            thử: in "Các đơn: " + ", ".join(orders_of(book, phone))
            lỗi ValueError e: in "Lỗi: <e>"
        nếu sub == "2":
            thử: (tên, số lượng) = top_medicine(book, phone)
                 in "Mua nhiều nhất: <tên> (<số lượng>)"
            lỗi ValueError e: in "Lỗi: <e>"
        nếu sub khác: in "Lựa chọn không hợp lệ."
    nếu choice == "3":
        order = nhập "Mã đơn: "
        thử: phone = cancel_order(book, order)
             in "Đã hủy đơn của khách <phone>."
        lỗi ValueError e: in "Lỗi: <e>"
    nếu choice == "4":
        in "Đang lưu <len(book["orders"])> đơn. Tạm biệt!"
        dừng chương trình
    nếu choice khác:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

### 3.2. Các hàm nghiệp vụ

```
parse_items(text):
    items = []; seen = set()
    với mỗi phần trong text.split(","):
        raw = phần.strip()
        nếu raw không khớp mẫu mã(2-8 chữ/số) + khoảng trắng + x/X + số lượng(1-10):
            ném ValueError("Dòng thuốc sai dạng: " + raw)
        code = mã.upper(); quantity = int(số lượng)
        nếu code đã có trong seen:
            ném ValueError("Thuốc lặp trong đơn: " + code)
        thêm code vào seen; thêm (code, quantity) vào items
    trả items

add_order(book, phone_text, items_text):
    phone = normalize_phone(phone_text)   # kiểm tra SĐT trước
    items = parse_items(items_text)       # kiểm tra toàn bộ thuốc
    order_code = "DT%04d" % book["next"]  # chỉ lấy mã sau khi dữ liệu hợp lệ
    orders[order_code] = {"phone": phone, "items": items}
    by_phone.setdefault(phone, []).append(order_code)
    book["next"] += 1
    trả order_code

orders_of(book, phone_text):
    phone = normalize_phone(phone_text)
    codes = by_phone.get(phone)
    nếu codes rỗng hoặc không có: ném ValueError("Khách " + phone + " chưa có đơn")
    trả list(codes)

top_medicine(book, phone_text):
    codes = orders_of(book, phone_text)
    totals = {} (giữ thứ tự xuất hiện đầu tiên)
    với mỗi mã đơn trong codes:
        với mỗi (code, quantity) trong orders[mã đơn]["items"]:
            totals[code] += quantity
    chọn code có tổng lớn nhất; chỉ cập nhật khi tổng lớn hơn hẳn
    (tổng bằng nhau giữ code xuất hiện trước)
    trả (best_code, best_total)

cancel_order(book, order_text):
    code = order_text.strip().upper()
    nếu code không có trong orders: ném ValueError("Không có đơn " + code)
    phone = orders.pop(code)["phone"]
    xóa code khỏi by_phone[phone]
    nếu by_phone[phone] rỗng: xóa khóa phone khỏi by_phone
    trả phone
```

## 4. Hai dict sau từng thao tác của màn hình mẫu

### 4.1. Ban đầu (`make_book()`)

```python
orders = {
    "DT0001": {"phone": "0912345678", "items": [("PARA", 2), ("VITC", 1)]},
    "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]},
    "DT0003": {"phone": "0912345678", "items": [("VITC", 3)]},
}
by_phone = {
    "0912345678": ["DT0001", "DT0003"],
    "0987654321": ["DT0002"],
}
next = 4
```

### 4.2. Các thao tác của màn hình mẫu và các lượt sau (theo `KEYS` trong `kiem_tra.py`)

| Bước | Thao tác | `orders` sau thao tác | `by_phone` sau thao tác | `next` | Kết quả in ra |
|---:|---|---|---|---|---|
| 1 | Chọn `2`, SĐT `0912345678`, chọn `1` | Không đổi (DT0001–DT0003) | Không đổi | 4 | `Các đơn: DT0001, DT0003` |
| 2 | Chọn `2`, SĐT `0912345678`, chọn `2` | Không đổi | Không đổi | 4 | `Mua nhiều nhất: VITC (4)` (PARA 2, VITC 1+3=4) |
| 3 | Chọn `1`, SĐT `0987654321`, thuốc `PARA x1, VITC x2, para x3` | Không đổi (lỗi không lấy mã) | Không đổi | 4 | `Lỗi: Thuốc lặp trong đơn: PARA` |
| 4 | Chọn `1`, SĐT `0987654321`, thuốc `AMOX 2` | Không đổi | Không đổi | 4 | `Lỗi: Dòng thuốc sai dạng: AMOX 2` |
| 5 | Chọn `1`, SĐT `0987 654 321`, thuốc `AMOX x2` | Thêm `"DT0004": {"phone": "0987654321", "items": [("AMOX", 2)]}` | `"0987654321": ["DT0002", "DT0004"]` | 5 | `Đã tạo đơn DT0004.` |
| 6 | Chọn `2`, SĐT `0900000000`, chọn `1` | Không đổi | Không đổi (không có khóa `0900000000`) | 5 | `Lỗi: Khách 0900000000 chưa có đơn` |
| 7 | Chọn `2`, SĐT `0912345678`, chọn `3` | Không đổi | Không đổi | 5 | `Lựa chọn không hợp lệ.` |
| 8 | Chọn `3`, mã `dt0001` | Xóa `DT0001`; còn `DT0002`, `DT0003`, `DT0004` | `"0912345678": ["DT0003"]`; `"0987654321": ["DT0002", "DT0004"]` | 5 | `Đã hủy đơn của khách 0912345678.` |
| 9 | Chọn `3`, mã `DT0009` | Không đổi | Không đổi | 5 | `Lỗi: Không có đơn DT0009` |
| 10 | Chọn `2`, SĐT `0912345678`, chọn `1` | Không đổi | Không đổi | 5 | `Các đơn: DT0003` |
| 11 | Chọn `5` ở menu chính | Không đổi | Không đổi | 5 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |
| 12 | Chọn `4` | Không đổi; còn 3 đơn (`DT0002`, `DT0003`, `DT0004`) | Không đổi | 5 | `Đang lưu 3 đơn. Tạm biệt!` |

Sau bước 8, hai dict đầy đủ là:

```python
orders = {
    "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]},
    "DT0003": {"phone": "0912345678", "items": [("VITC", 3)]},
    "DT0004": {"phone": "0987654321", "items": [("AMOX", 2)]},
}
by_phone = {
    "0912345678": ["DT0003"],
    "0987654321": ["DT0002", "DT0004"],
}
next = 5
```

Nếu sau đó hủy tiếp `DT0003` (bẫy 4):

```python
orders = {
    "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]},
    "DT0004": {"phone": "0987654321", "items": [("AMOX", 2)]},
}
by_phone = {"0987654321": ["DT0002", "DT0004"]}  # đã xóa khóa 0912345678 vì hết đơn
next = 5
```

Lúc này tra `0912345678` báo `Khách 0912345678 chưa có đơn`, còn hủy lại `DT0003` báo `Không có đơn DT0003`.

## 5. Vì sao tạo mã đơn sau khi kiểm tra xong dữ liệu

Mã đơn là số thứ tự tăng dần và phải liền mạch giữa các đơn hợp lệ. Nếu lấy mã (và tăng `next`) trước rồi mới kiểm tra số điện thoại/thuốc, một đơn lỗi sẽ để lại khoảng trống mã (ví dụ đơn lỗi chiếm `DT0004`, đơn hợp lệ sau thành `DT0005`). Vì vậy `add_order` thực hiện:

1. `normalize_phone` — kiểm tra số điện thoại.
2. `parse_items` — kiểm tra toàn bộ dòng thuốc, kể cả trùng lặp.
3. Chỉ khi cả hai bước không ném lỗi mới sinh `order_code = f"DT{book['next']:04d}"`, ghi vào `orders`/`by_phone` rồi tăng `next`.

Nếu có lỗi ở bất kỳ bước nào, ngoại lệ được ném ra trước khi thay đổi `book`, nên `orders`, `by_phone`, `next` giữ nguyên. Điều này cũng được `kiem_tra.py` kiểm tra: sau khi `add_order` lỗi với `"PARA x99"`, `book["next"]` không đổi.

## 6. Big-O tra đơn theo khách so với duyệt list toàn bộ đơn

Gọi:

- `n`: tổng số đơn toàn chuỗi nhà thuốc;
- `d`: số đơn của một khách (`d` trung bình nhỏ hơn `n` rất nhiều khi chuỗi lớn);
- `k`: số dòng thuốc trong một đơn;
- `m`: số loại thuốc khác nhau của một khách.

| Thao tác | Cách cũ: list toàn bộ đơn | Cách mới: dict `orders` + `by_phone` |
|---|---|---|
| Tìm đơn của một khách | Duyệt list `n` đơn, so sánh số điện thoại: **O(n)** | Tra `by_phone[phone]` trực tiếp: **O(1)** trung bình; trả bản sao list mã đơn: **O(d)** |
| Lấy danh sách mã đơn | **O(n)** | **O(1 + d)** (chỉ chép list của riêng khách, không đụng đơn người khác) |
| Thuốc mua nhiều nhất | **O(n·k)** nếu duyệt cả chuỗi rồi lọc theo khách | **O(d·k + m)**: chỉ cộng đơn của khách đó |
| Tạo đơn | **O(1)** thêm vào list (nhưng tra cứu sau này chậm) | **O(k)** kiểm tra/đọc dòng thuốc + **O(1)** trung bình ghi dict; kiểm tra trùng bằng `set` là **O(1)** trung bình mỗi thuốc |
| Hủy đơn | **O(n)** tìm và xóa trong list | Tra `orders`: **O(1)** trung bình; xóa khỏi list của khách: **O(d)** do `list.remove` phải dời phần tử |

- Với **bẫy 5**: 30.000 đơn của 3.000 khách, mỗi khách trung bình `d = 10` đơn. 3.000 lần tra bằng dict tốn khoảng `3.000 × 10 = 30.000` bước xử lý đơn của khách, không duyệt 30.000 đơn toàn chuỗi. Cách cũ sẽ tốn khoảng `3.000 × 30.000 = 90.000.000` phép so sánh, dễ vượt 3 giây. Hàm `orders_of` chỉ tra dict và chép list nên không có vòng lặp duyệt đơn (đúng yêu cầu `kiem_tra.py` kiểm tra).
- Bộ nhớ: `orders` lưu toàn bộ đơn và dòng thuốc: **O(tổng số dòng thuốc)**; `by_phone` lưu mỗi mã đơn đúng một lần trong list của khách: **O(n)**. Việc dùng thêm `by_phone` tốn O(n) bộ nhớ nhưng đổi lấy tra cứu O(1) thay vì O(n).
