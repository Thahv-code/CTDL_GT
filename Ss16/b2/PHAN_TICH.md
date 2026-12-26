# PHÂN TÍCH VÀ THIẾT KẾ – LOTTE CINEMA TICKET GATE CLI

## 1. Cấu trúc dữ liệu

Chương trình làm việc với hai cấu trúc chính:

```python
tickets = {                     # dict: mã vé -> ghế, theo thứ tự bán
    "LT1001": "F07",
    "LT1002": "F08",
    "LT1003": "G01",
    "LT1004": "G02",
    "LT1005": "H10",
    "LT1006": "H11",
    "LT1007": "A01",
    "LT1008": "A02",
}
scanned = set()                 # set: các mã vé đã quét, không trùng nhau
```

- `tickets` là **dict mã vé → ghế** theo thứ tự bán của suất chiếu. Khi hoàn vé, khóa mã vé bị xóa khỏi dict (ghế được mở bán lại, vé không còn thuộc suất chiếu).
- `scanned` là **set các mã vé đã quét**. Chỉ cần biết một mã đã quét hay chưa, không cần giá trị đi kèm; ghế của vé đã quét vẫn tra từ `tickets`.
- Mã vé được chuẩn hóa bằng `str(code_text).strip().upper()`: bỏ khoảng trắng hai đầu, không phân biệt hoa thường.

## 2. Input / Output từng chức năng và từng bẫy

### 2.1. Hàm nghiệp vụ trong `quet_ve.py`

| Hàm | Input | Output hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| `normalize_code(code_text)` | Chuỗi mã vé | Mã vé đã bỏ khoảng trắng hai đầu và viết hoa; ví dụ `" lt1001 "` → `"LT1001"` | — |
| `scan(tickets, scanned, code_text)` | Dict `tickets`, set `scanned`, mã vé | Nếu vé có trong suất chiếu và chưa quét: thêm mã vào `scanned`, trả ghế; ví dụ quét `" lt1001 "` → `"F07"` | `ValueError("Vé không thuộc suất chiếu này: <MÃ>")` khi mã không có trong `tickets` (vé suất khác, vé lạ, vé đã hoàn). `ValueError("Vé <MÃ> đã quét, ghế <ghế>")` khi mã đã có trong `scanned` (bẫy 1), không đổi `scanned` |
| `refund(tickets, scanned, code_text)` | Dict `tickets`, set `scanned`, mã vé | Nếu vé có trong suất chiếu và chưa quét: `tickets.pop(code)` xóa vé khỏi suất chiếu, trả ghế được mở bán lại; vé không còn thuộc suất chiếu | `ValueError("Vé đã quét, không hoàn được")` khi mã đã có trong `scanned` (bẫy 3). `ValueError("Vé không thuộc suất chiếu này: <MÃ>")` khi mã không có trong `tickets`, kể cả vé vừa hoàn (bẫy 2) |
| `arrived_line(tickets, scanned)` | Dict `tickets`, set `scanned` | Chuỗi `"Đã vào k/n khách"` với `k = len(scanned)`, `n = len(tickets)` (bẫy 4: sau khi hoàn vé, `n` giảm) | — |
| `not_arrived(tickets, scanned)` | Dict `tickets`, set `scanned` | List `"mã (ghế)"` của các vé chưa quét theo đúng thứ tự bán trong `tickets`; tất cả đã vào thì trả `[]` | — |

### 2.2. Chương trình menu `main.py`

| Chức năng | Input | Output khi thành công | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Quét vé | Lựa chọn `1`; mã vé | `Mời vào, ghế F07.` | `Lỗi: Vé LT1001 đã quét, ghế F07`; `Lỗi: Vé không thuộc suất chiếu này: LT2001` |
| 2. Hoàn vé | Lựa chọn `2`; mã vé | `Đã hoàn vé, ghế H10 được mở bán lại.` | `Lỗi: Vé đã quét, không hoàn được`; `Lỗi: Vé không thuộc suất chiếu này: <MÃ>` |
| 3. Thống kê → `1` | Lựa chọn `3`; lựa chọn `1` | `Đã vào 2/7 khách` | — |
| 3. Thống kê → `2` | Lựa chọn `3`; lựa chọn `2` | `Chưa vào: LT1002 (F08), LT1004 (G02), ...`; nếu tất cả đã vào: `Chưa vào: không có` | — |
| 3. Thống kê → lựa chọn khác | Lựa chọn `3`; lựa chọn không phải `1`/`2` | — | `Lựa chọn không hợp lệ.` |
| 4. Thoát | Lựa chọn `4` | `Đã vào 2/7 khách. Đóng cửa phòng chiếu!` rồi kết thúc | — |
| Lựa chọn menu chính khác `1`–`4` | Ví dụ `8` | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi in lại menu |

### 2.3. Các bẫy dữ liệu

- **Bẫy 1 — quét hai lần:** lần đầu `scan(tickets, scanned, "lt1001")` thêm `"LT1001"` vào `scanned` và trả ghế `F07`. Lần hai mã `LT1001` đã nằm trong `scanned` nên báo `Vé LT1001 đã quét, ghế F07`; `scanned` và số khách đã vào không đổi.
- **Bẫy 2 — vé lạ, vé đã hoàn:** mã không có trong `tickets` (ví dụ `LT2001`, hoặc `LT1005` sau khi hoàn) bị `scan` và `refund` từ chối với `Vé không thuộc suất chiếu này: <MÃ>`.
- **Bẫy 3 — hoàn vé đã quét:** `refund` kiểm tra mã trong `scanned` trước; vé đã quét bị từ chối với `Vé đã quét, không hoàn được`, không bị xóa khỏi `tickets` và vẫn tính là đã vào.
- **Bẫy 4 — thống kê:** `refund` xóa vé khỏi `tickets` nên tổng số vé `n` giảm (ví dụ 8 → 7). `arrived_line` dùng `len(scanned)` và `len(tickets)` nên in đúng `Đã vào 2/7 khách`. `not_arrived` duyệt `tickets.items()` theo thứ tự bán nên danh sách chưa vào giữ đúng thứ tự; khi tất cả vé còn lại đã quét thì trả `[]` và giao diện in `Chưa vào: không có`.
- **Bẫy 5 — sự kiện lớn:** `tickets` là dict nên tra vé O(1) trung bình; `scanned` là set nên kiểm tra/thêm mã O(1) trung bình. `scan` không duyệt danh sách vé, vì vậy 50.000 lần quét trên suất 100.000 vé chỉ tốn khoảng 50.000 thao tác băm, không phải 50.000 × 100.000 phép so sánh.

## 3. Luồng chương trình

### 3.1. Menu chính (`main.py`)

```
tickets = make_show()
scanned = set()
lặp mãi:
    show_menu()
    choice = nhập "Chọn chức năng (1-4): ", bỏ khoảng trắng
    nếu choice == "1":
        code = nhập "Mã vé: "
        thử: ghế = scan(tickets, scanned, code)
             in "Mời vào, ghế <ghế>."
        lỗi ValueError e: in "Lỗi: <e>"
    nếu choice == "2":
        code = nhập "Mã vé: "
        thử: ghế = refund(tickets, scanned, code)
             in "Đã hoàn vé, ghế <ghế> được mở bán lại."
        lỗi ValueError e: in "Lỗi: <e>"
    nếu choice == "3":
        in "1. Số khách đã vào  2. Vé chưa vào"
        sub = nhập "Chọn: ", bỏ khoảng trắng
        nếu sub == "1":
            in arrived_line(tickets, scanned)
        nếu sub == "2":
            missing = not_arrived(tickets, scanned)
            nếu missing rỗng: in "Chưa vào: không có"
            ngược lại: in "Chưa vào: " + ", ".join(missing)
        nếu sub khác:
            in "Lựa chọn không hợp lệ."
    nếu choice == "4":
        in arrived_line(tickets, scanned) + ". Đóng cửa phòng chiếu!"
        dừng chương trình
    nếu choice khác:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

### 3.2. Các hàm nghiệp vụ

```
scan(tickets, scanned, code_text):
    code = code_text.strip().upper()
    nếu code không có trong tickets:
        ném ValueError("Vé không thuộc suất chiếu này: " + code)
    nếu code có trong scanned:
        ném ValueError("Vé " + code + " đã quét, ghế " + tickets[code])
    thêm code vào scanned
    trả tickets[code]

refund(tickets, scanned, code_text):
    code = code_text.strip().upper()
    nếu code có trong scanned:
        ném ValueError("Vé đã quét, không hoàn được")
    nếu code không có trong tickets:
        ném ValueError("Vé không thuộc suất chiếu này: " + code)
    ghế = tickets.pop(code)
    trả ghế

arrived_line(tickets, scanned):
    trả "Đã vào " + len(scanned) + "/" + len(tickets) + " khách"

not_arrived(tickets, scanned):
    kết quả = []
    với mỗi (code, ghế) trong tickets.items():   # giữ thứ tự bán
        nếu code không có trong scanned:
            thêm "code (ghế)" vào kết quả
    trả kết quả
```

## 4. Vì sao vé đã quét là set, vé của suất chiếu là dict

- **`tickets` là dict** vì mỗi mã vé cần ánh xạ tới một ghế cụ thể (`tickets[code]`), cần tra cứu nhanh O(1) trung bình, cần hỗ trợ xóa vé khi hoàn (`pop`) và cần **giữ thứ tự bán** để `not_arrived` liệt kê vé chưa vào đúng thứ tự bán. Dict của Python giữ thứ tự chèn của khóa nên đáp ứng cả ba yêu cầu.
- **`scanned` là set** vì chỉ cần trả lời câu hỏi "mã vé này đã quét chưa?" và đếm số vé đã quét. Set không lưu giá trị kèm theo, không cho trùng phần tử, kiểm tra `in`/thêm `add` trung bình O(1), `len` O(1). Nếu dùng list, mỗi lần kiểm tra `code in ds_da_quet` phải duyệt tuyến tính O(s) (s là số vé đã quét); với 50.000 lần quét sẽ thành O(s²) rất chậm, đúng chỗ nghẽn của bản thử nghiệm cũ.

## 5. Big-O của `scan`, `refund`, `not_arrived`

Gọi:

- `n`: số vé hiện còn trong suất chiếu (`len(tickets)`);
- `s`: số vé đã quét (`len(scanned)`, luôn `s ≤ n`);
- `L`: độ dài chuỗi mã vé.

| Hàm | Chi phí | Giải thích |
|---|---|---|
| `scan` | **O(L)** để chuẩn hóa + **O(1)** trung bình | `code in tickets` tra dict O(1) trung bình; `code in scanned` và `scanned.add(code)` trên set O(1) trung bình; không duyệt danh sách vé. Với 100.000 vé và 50.000 lần quét, tổng khoảng O(50.000), đạt giới hạn 2 giây |
| `refund` | **O(L)** + **O(1)** trung bình | Kiểm tra `scanned` O(1) trung bình, kiểm tra và `tickets.pop(code)` O(1) trung bình. Không cần dời phần tử như list |
| `arrived_line` | **O(1)** | `len(scanned)`, `len(tickets)` đều O(1) |
| `not_arrived` | **O(n)** thời gian, **O(n)** bộ nhớ kết quả | Phải xem mọi vé còn lại trong `tickets.items()` để biết vé nào chưa quét và giữ thứ tự bán; mỗi phép kiểm tra `code not in scanned` là O(1) trung bình |
| `make_show` | **O(1)** (8 vé cố định) | Tạo dict mẫu |

- So sánh bản cũ dùng list cho vé đã quét: `scan` kiểm tra `in` list tốn O(s); 50.000 lần quét tốn O(s²) ≈ 1,25 tỉ phép so sánh nên dễ quá 2 giây. Bản mới dùng set: mỗi lần quét O(1) trung bình nên 50.000 lần quét chỉ khoảng 50.000 bước.
- Bộ nhớ: `tickets` lưu tối đa `n` cặp mã → ghế: O(n); `scanned` lưu tối đa `s` mã: O(s); tổng O(n + s) = O(n).

## 6. Bảng `scanned` và số vé sau từng thao tác của màn hình mẫu

### 6.1. Ban đầu (`make_show()`)

```python
tickets = {
    "LT1001": "F07", "LT1002": "F08", "LT1003": "G01", "LT1004": "G02",
    "LT1005": "H10", "LT1006": "H11", "LT1007": "A01", "LT1008": "A02",
}
scanned = set()
```

Số vé: **8**; số khách đã vào: **0**.

### 6.2. Các thao tác của màn hình mẫu và các lượt sau (theo `KEYS` trong `kiem_tra.py`)

| Bước | Thao tác | `tickets` (số vé / thay đổi) | `scanned` sau thao tác | Kết quả in ra |
|---:|---|---|---|---|
| 1 | Chọn `1`, mã `LT1001` | 8 vé, không đổi | `{"LT1001"}` | `Mời vào, ghế F07.` |
| 2 | Chọn `1`, mã `lt1001` | 8 vé, không đổi (lỗi) | `{"LT1001"}` | `Lỗi: Vé LT1001 đã quét, ghế F07` |
| 3 | Chọn `1`, mã `LT2001` | 8 vé, không đổi (lỗi) | `{"LT1001"}` | `Lỗi: Vé không thuộc suất chiếu này: LT2001` |
| 4 | Chọn `1`, mã `lt1003` | 8 vé, không đổi | `{"LT1001", "LT1003"}` | `Mời vào, ghế G01.` |
| 5 | Chọn `2`, mã `LT1005` | 7 vé, xóa `LT1005` (ghế H10 mở bán lại) | `{"LT1001", "LT1003"}` | `Đã hoàn vé, ghế H10 được mở bán lại.` |
| 6 | Chọn `2`, mã `LT1003` | 7 vé, không đổi (lỗi) | `{"LT1001", "LT1003"}` | `Lỗi: Vé đã quét, không hoàn được` |
| 7 | Chọn `3`, chọn `1` | 7 vé, không đổi | `{"LT1001", "LT1003"}` | `Đã vào 2/7 khách` |
| 8 | Chọn `3`, chọn `2` | 7 vé, không đổi | `{"LT1001", "LT1003"}` | `Chưa vào: LT1002 (F08), LT1004 (G02), LT1006 (H11), LT1007 (A01), LT1008 (A02)` |
| 9 | Chọn `3`, chọn `9` | 7 vé, không đổi | `{"LT1001", "LT1003"}` | `Lựa chọn không hợp lệ.` |
| 10 | Chọn `1`, mã `LT1005` | 7 vé, không đổi (lỗi) | `{"LT1001", "LT1003"}` | `Lỗi: Vé không thuộc suất chiếu này: LT1005` |
| 11 | Chọn `8` ở menu chính | 7 vé, không đổi | `{"LT1001", "LT1003"}` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |
| 12 | Chọn `4` | 7 vé, không đổi | `{"LT1001", "LT1003"}` | `Đã vào 2/7 khách. Đóng cửa phòng chiếu!` |

Sau bước 5, `tickets` còn:

```python
tickets = {
    "LT1001": "F07", "LT1002": "F08", "LT1003": "G01", "LT1004": "G02",
    "LT1006": "H11", "LT1007": "A01", "LT1008": "A02",
}
# thứ tự bán vẫn giữ nguyên; LT1005 đã bị xóa nên không còn trong suất chiếu
```

### 6.3. Bẫy 4 — quét hết các vé còn lại

Tiếp tục từ trạng thái bước 5 (7 vé, `scanned = {"LT1001", "LT1003"}`), quét lần lượt `LT1002`, `LT1004`, `LT1006`, `LT1007`, `LT1008`:

| Sau khi quét thêm | `tickets` | `scanned` | Kết quả |
|---|---|---|---|
| `LT1002` | 7 vé | `{"LT1001", "LT1002", "LT1003"}` | `Mời vào, ghế F08.` |
| `LT1004` | 7 vé | `{"LT1001", "LT1002", "LT1003", "LT1004"}` | `Mời vào, ghế G02.` |
| `LT1006` | 7 vé | thêm `"LT1006"`, tổng 5 | `Mời vào, ghế H11.` |
| `LT1007` | 7 vé | thêm `"LT1007"`, tổng 6 | `Mời vào, ghế A01.` |
| `LT1008` | 7 vé | `{"LT1001", ..., "LT1004", "LT1006", "LT1007", "LT1008"}` (7 mã) | `Mời vào, ghế A02.` |

Khi đó:

- `arrived_line(tickets, scanned)` → `"Đã vào 7/7 khách"`.
- `not_arrived(tickets, scanned)` → `[]`; giao diện in `Chưa vào: không có`.
- Nếu quét lại `LT1001` → vẫn báo `Vé LT1001 đã quét, ghế F07`, `scanned` vẫn 7 mã.
