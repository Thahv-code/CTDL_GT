# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 0. Cấu trúc dữ liệu và chuẩn hóa

`passengers` là list hành khách theo đúng thứ tự check-in, mỗi hành khách là một list 3 phần tử:

```python
passengers = [
    ["VJ1001", "Thường", "12C"],
    ["VJ1002", "SkyBoss", "2A"],
    ["VJ1003", "Thường", "31F"],
    ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
    ["VJ1005", "Thường", "31A"],
    ["VJ1006", "SkyBoss", "1C"],
]
#       [mã vé,   nhóm,       ghế]
```

Quy tắc chuẩn hóa khi nhập:

- **Mã vé:** bỏ khoảng trắng hai đầu, viết hoa; phải khớp đúng `VJ` + 4 chữ số (`^VJ[0-9]{4}$`). Ví dụ `vj1007` → `VJ1007`.
- **Nhóm:** bỏ khoảng trắng hai đầu, so không phân biệt hoa thường với 3 tên chuẩn trong `GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]`; lưu về đúng tên chuẩn. Ví dụ `thường` → `Thường`, ` skyboss ` → `SkyBoss`.
- **Ghế:** bỏ khoảng trắng hai đầu, viết hoa; phải gồm hàng 1–40 (không có số 0 đứng đầu) và đúng một chữ A–F. Ví dụ `25d` → hàng 25, chữ `D`, lưu `25D`.
- Mã vé và ghế đều so sánh không phân biệt hoa thường; dữ liệu lưu vào list luôn ở dạng chuẩn.

## 1. Input / Output

### 1.1. Bảng theo chức năng chương trình (`main.py`)

| Chức năng | Dữ liệu nhập | Kết quả in ra khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Lựa chọn `1` | Mỗi khách một dòng `<số thứ tự>. <mã> \| <nhóm> \| ghế <ghế>` theo thứ tự lên máy bay; danh sách trống thì in `Không còn khách chờ` | Không sửa danh sách check-in (Bẫy 5) |
| 2. Check-in hành khách | Lựa chọn `2`; mã vé; nhóm; ghế | `Đã check-in <MÃ>` (mã viết hoa); thêm khách vào cuối `passengers` | In `Lỗi: <thông báo>` tương ứng (xem bảng hàm); dữ liệu lỗi không thêm vào danh sách |
| 3. Mời khách lên máy bay | Lựa chọn `3`; số khách `k` | `Mời lên máy bay: <mã>, <mã>, ...`; xóa đúng `k` khách được mời khỏi `passengers` | `Lỗi: Số khách phải từ 1 đến <n>` (n là số khách đang chờ) khi `k` là `0`, lớn hơn `n` hoặc không phải số nguyên; danh sách không đổi (Bẫy 4) |
| 4. Thoát | Lựa chọn `4` | `Còn <n> khách chờ. Tạm biệt!` rồi kết thúc | — |
| Menu chính sai | Ví dụ `6`, `x`, chuỗi rỗng | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi in lại menu chính |

Ví dụ màn hình mẫu ban đầu (chức năng 1):

```
1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B
2. VJ1002 | SkyBoss | ghế 2A
3. VJ1006 | SkyBoss | ghế 1C
4. VJ1005 | Thường | ghế 31A
5. VJ1003 | Thường | ghế 31F
6. VJ1001 | Thường | ghế 12C
```

### 1.2. Bảng theo hàm nghiệp vụ (`len_may_bay.py`)

| Hàm | Input | Output hợp lệ | Lỗi / bẫy (`ValueError`) |
|---|---|---|---|
| `parse_seat(text)` | Chuỗi ghế, có thể có khoảng trắng và chữ thường | `(hàng, chữ in hoa)`; `" 31f "` → `(31, "F")`; `"1A"` → `(1, "A")`; `"40F"` → `(40, "F")` | `Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F` với `"0A"`, `"41A"`, `"12G"`, `"A12"`, `"12"`, `""`, `"01A"` (Bẫy 2, 3) |
| `group_rank(name)` | Tên nhóm, có thể có khoảng trắng, khác hoa thường | Hạng nguyên: `Hỗ trợ đặc biệt` → `0`, `SkyBoss` → `1`, `Thường` → `2`; `" skyboss "` → `1` | `Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường` với `"VIP"`, `""`, tên khác (Bẫy 2) |
| `khoa_xep(passenger)` | Một hành khách `[mã, nhóm, ghế]` | Bộ ba khóa `(hạng nhóm, -hàng, chữ ghế)`: `["VJ1005", "Thường", "31A"]` → `(2, -31, "A")` | Không có lỗi với dữ liệu đã chuẩn hóa (dùng `group_rank` và `parse_seat` bên trong) |
| `check_in(passengers, ticket, group, seat)` | List `passengers`; mã vé; nhóm; ghế (có thể khác hoa thường/khoảng trắng) | Chuẩn hóa cả ba trường, thêm `[MÃ, nhóm chuẩn, ghế chuẩn]` vào cuối `passengers`, trả mã vé viết hoa. `("vj1007", "thường", "25d")` → trả `"VJ1007"`, thêm `["VJ1007", "Thường", "25D"]` | `Mã vé phải có dạng VJ và 4 chữ số`; `Hành khách đã check-in: <MÃ>` khi trùng mã (kể cả `vj1002` với `VJ1002`); lỗi của `group_rank`; lỗi của `parse_seat`; `Ghế <GHẾ> đã có người` khi trùng ghế (kể cả `31f` với `31F`, in ghế chuẩn viết hoa). Có lỗi thì `passengers` không đổi (Bẫy 2, 3) |
| `boarding_order(passengers)` | List `passengers` (không bị sửa) | List **mới** đã sao chép sâu, xếp theo thứ tự lên máy bay bằng Insertion sort; dữ liệu mẫu → `["VJ1004", "VJ1002", "VJ1006", "VJ1005", "VJ1003", "VJ1001"]`; list rỗng → `[]` | Không dùng `sort()`/`sorted()`; không làm đổi `passengers` (Bẫy 5) |
| `board(passengers, k_text)` | List `passengers`; chuỗi số khách `k` | `k` nguyên từ 1 đến `len(passengers)`: lấy `k` khách đầu của `boarding_order(passengers)`, xóa họ khỏi `passengers` (sửa trực tiếp list), trả list mã vé theo thứ tự được mời. Ví dụ `board(p, "2")` với dữ liệu mẫu → `["VJ1004", "VJ1002"]`, `len(p)` còn 4 | `Số khách phải từ 1 đến <n>` với `"0"`, `"x"`, số lớn hơn `n` (ví dụ `"5"` khi còn 4 khách); mọi lỗi không xóa khách nào (Bẫy 4) |

### 1.3. Các bẫy dữ liệu và cách xử lý

- **Bẫy 1 — Ba khóa xếp:** khóa `(group_rank, -row, letter)` so theo thứ tự từ điển của tuple: nhóm tăng dần (0 → 2), trong cùng nhóm hàng giảm dần nhờ dấu âm (`-31 < -12` nên hàng 31 đứng trước hàng 12), cùng hàng thì chữ ghế tăng dần (`"A" < "F"` nên `31A` trước `31F`). Ví dụ nhóm Thường: `31A` → `31F` → `12C`.
- **Bẫy 2 — Viết khác kiểu:** mã vé được `.strip().upper()` rồi kiểm tra mẫu `VJ[0-9]{4}`; nhóm so bằng `.strip().lower()` với từng tên chuẩn rồi trả về tên trong `GROUPS`; ghế được `.strip().upper()` rồi tách hàng/chữ, trả ghế chuẩn. Vì vậy `vj1007`, `thường`, `25d` được lưu thành `VJ1007`, `Thường`, `25D`.
- **Bẫy 3 — Trùng:** `check_in` duyệt `passengers`, so mã vé đã viết hoa với từng mã (viết hoa) để báo `Hành khách đã check-in: <MÃ>`; so ghế chuẩn viết hoa với từng ghế (viết hoa) để báo `Ghế <GHẾ> đã có người`. Cả hai trường hợp đều không thêm hành khách mới.
- **Bẫy 4 — Mời quá số khách:** `board` đếm `n = len(passengers)` và kiểm tra `k` là số nguyên trong `1..n` trước khi xếp thứ tự hay xóa; `"0"`, `"x"`, số lớn hơn `n` đều báo `Số khách phải từ 1 đến <n>`. Khi `k = n` hợp lệ, toàn bộ khách bị xóa khỏi `passengers`, trả đủ danh sách mã, danh sách trở thành `[]`; lần xem sau in `Không còn khách chờ`.
- **Bẫy 5 — Không sửa danh sách check-in khi xem:** `boarding_order` tạo bản sao sâu `rows = [list(p) for p in passengers]` rồi chỉ chèn/dời trên `rows`. Xem thứ tự nhiều lần vẫn không đổi `passengers`; không dùng `sort()`/`sorted()`.

## 2. Luồng chương trình

### 2.1. Menu chính (`main.py`)

```
passengers = make_passengers()
lặp mãi:
    show_menu()
    lua_chon = nhập "Chọn chức năng (1-4): ", bỏ khoảng trắng
    nếu lua_chon == "1":
        thu_tu = boarding_order(passengers)      # bản sao đã xếp
        nếu thu_tu rỗng:
            in "Không còn khách chờ"
        ngược lại:
            với i = 1..len(thu_tu):
                in "<i>. <mã> | <nhóm> | ghế <ghế>"
    ngược lại nếu lua_chon == "2":
        ma_ve = nhập "Mã vé: "
        nhom = nhập "Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): "
        ghe = nhập "Ghế: "
        thử:
            ma = check_in(passengers, ma_ve, nhom, ghe)
        lỗi ValueError e: in "Lỗi: <e>"
        thành công: in "Đã check-in <ma>"
    ngược lại nếu lua_chon == "3":
        k_text = nhập "Số khách: "
        thử:
            danh_sach_ma = board(passengers, k_text)
        lỗi ValueError e: in "Lỗi: <e>"
        thành công: in "Mời lên máy bay: " + các mã nối bằng ", "
    ngược lại nếu lua_chon == "4":
        in "Còn <len(passengers)> khách chờ. Tạm biệt!"
        thoát vòng lặp
    ngược lại:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

Mọi lỗi dữ liệu đều bắt bằng `except ValueError`, in `Lỗi: ...` rồi quay lại menu chính; chương trình không dừng vì dữ liệu sai.

### 2.2. Các hàm nghiệp vụ (`len_may_bay.py`)

```
parse_seat(text):
    raw = text bỏ khoảng trắng hai đầu, viết hoa
    nếu raw không khớp (hàng 1-40 không có số 0 đầu) + một chữ A-F:
        ném ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    hàng = int(raw[:-1]); chữ = raw[-1]
    trả (hàng, chữ)

group_rank(name):
    raw = name bỏ khoảng trắng hai đầu, viết thường
    với index, group trong GROUPS:
        nếu raw == group viết thường: trả index
    ném ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")

khoa_xep(passenger):
    (hàng, chữ) = parse_seat(passenger[2])
    trả (group_rank(passenger[1]), -hàng, chữ)

check_in(passengers, ticket, group, seat):
    ma_ve = ticket bỏ khoảng trắng, viết hoa
    nếu ma_ve không khớp mẫu VJ + 4 chữ số:
        ném ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    nếu đã có passenger trong passengers cùng mã vé (không phân biệt hoa thường):
        ném ValueError("Hành khách đã check-in: " + ma_ve)
    ten_nhom = GROUPS[group_rank(group)]
    (hàng, chữ) = parse_seat(seat)
    ma_ghe = str(hàng) + chữ
    nếu đã có passenger trong passengers cùng ghế (không phân biệt hoa thường):
        ném ValueError("Ghế " + ma_ghe + " đã có người")
    thêm [ma_ve, ten_nhom, ma_ghe] vào cuối passengers
    trả ma_ve

boarding_order(passengers):
    rows = bản sao sâu của passengers
    với i từ 1 đến len(rows) - 1:
        current = rows[i]; current_key = khoa_xep(current)
        j = i - 1
        trong khi j >= 0 và khoa_xep(rows[j]) > current_key:
            rows[j + 1] = rows[j]       # dời sang phải
            j = j - 1
        rows[j + 1] = current           # chèn vào đúng chỗ
    trả rows

board(passengers, k_text):
    n = len(passengers)
    k = đổi k_text thành số nguyên (chỉ nhận chữ số, có thể có dấu)
    nếu không đổi được hoặc k < 1 hoặc k > n:
        ném ValueError("Số khách phải từ 1 đến " + n)
    thu_tu = boarding_order(passengers)  # bản sao, không đổi passengers
    duoc_moi = k phần tử đầu của thu_tu
    danh_sach_ma = mã vé của duoc_moi theo thứ tự
    passengers[:] = các passenger còn lại có mã không nằm trong tập danh_sach_ma
    trả danh_sach_ma
```

## 3. Khóa so sánh ba tiêu chí

Yêu cầu: **nhóm tăng dần** (Hỗ trợ đặc biệt → SkyBoss → Thường), **hàng ghế giảm dần** (hàng lớn hơn đứng trước), **chữ ghế tăng dần** (A → F). Ba tiêu chí có hai chiều khác nhau nên không thể đưa thẳng cả ba vào tuple cùng chiều; cách làm là đổi riêng hàng ghế thành số âm:

```python
def khoa_xep(passenger):
    hang_ghe, chu_ghe = parse_seat(passenger[2])
    return group_rank(passenger[1]), -hang_ghe, chu_ghe
```

- `group_rank` trả `0`, `1`, `2` → so sánh tuple cho nhóm nhỏ hơn (ưu tiên cao hơn) đứng trước.
- `-hang_ghe`: hàng 31 thành `-31`, hàng 12 thành `-12`; vì `-31 < -12` nên hàng 31 đứng trước hàng 12, tức hàng giảm dần. Hàng lớn hơn luôn cho số âm nhỏ hơn.
- `chu_ghe` là chuỗi một chữ cái `"A"` đến `"F"`: so sánh chuỗi cho A trước B trước … trước F, tức tăng dần.
- Python so sánh tuple lần lượt từ phần tử đầu: chỉ khi hạng nhóm bằng nhau mới xét `-hàng`, chỉ khi cùng hàng mới xét chữ ghế. Vì vậy tuple `(hạng nhóm, -hàng, chữ ghế)` biểu diễn đúng cả ba tiêu chí chỉ với một phép so sánh `<`/`>`.
- Nếu ba khóa bằng nhau hoàn toàn (trên thực tế không xảy ra vì mỗi ghế chỉ có một người), Insertion sort vẫn ổn định: phần tử đứng trước được giữ nguyên thứ tự.

Bảng khóa của 6 khách mẫu:

| Mã vé | Nhóm | Ghế | Hạng nhóm | Hàng | Khóa `(hạng, -hàng, chữ)` |
|---|---|---|---|---:|---|
| VJ1001 | Thường | 12C | 2 | 12 | `(2, -12, "C")` |
| VJ1002 | SkyBoss | 2A | 1 | 2 | `(1, -2, "A")` |
| VJ1003 | Thường | 31F | 2 | 31 | `(2, -31, "F")` |
| VJ1004 | Hỗ trợ đặc biệt | 18B | 0 | 18 | `(0, -18, "B")` |
| VJ1005 | Thường | 31A | 2 | 31 | `(2, -31, "A")` |
| VJ1006 | SkyBoss | 1C | 1 | 1 | `(1, -1, "C")` |

So sánh khóa cho ra đúng thứ tự mẫu:

1. `(0, -18, "B")` — VJ1004 (nhóm 0 nhỏ nhất).
2. `(1, -2, "A")` — VJ1002 (SkyBoss, hàng 2 trước hàng 1).
3. `(1, -1, "C")` — VJ1006.
4. `(2, -31, "A")` — VJ1005 (Thường, hàng 31; cùng hàng 31 thì A trước F).
5. `(2, -31, "F")` — VJ1003.
6. `(2, -12, "C")` — VJ1001 (hàng 12 sau hàng 31).

Cách viết tương đương nếu không dùng số âm là hàm so sánh ba nhánh: so hạng nhóm tăng dần; nếu bằng thì so hàng **giảm** dần; nếu cùng hàng thì so chữ ghế tăng dần. Trong bài dùng khóa tuple vì gọn và dùng trực tiếp được cho Insertion sort.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### 4.1. Giải thuật từng bước

Insertion sort xây dựng dần đoạn đầu đã xếp: sau bước `i`, đoạn `rows[0..i]` đã đúng thứ tự theo khóa.

1. Sao chép sâu `passengers` thành `rows = [list(p) for p in passengers]`.
2. Đặt `i = 1`.
3. Nếu `i >= len(rows)` thì kết thúc và trả `rows`.
4. Lấy `current = rows[i]` và tính `current_key = khoa_xep(current)`.
5. Đặt `j = i - 1`.
6. Trong khi `j >= 0` và `khoa_xep(rows[j]) > current_key`:
   - Dời `rows[j]` sang phải: `rows[j + 1] = rows[j]`.
   - Giảm `j` đi 1.
7. Chèn `current` vào chỗ trống: `rows[j + 1] = current`.
8. Tăng `i` lên 1 và quay lại bước 3.

Phần tử đang xét được "rút" ra khỏi vị trí `i`; các phần tử lớn hơn nó bị dời sang phải để mở chỗ. Vì chỉ dời trên bản sao nên `passengers` gốc giữ nguyên thứ tự check-in.

### 4.2. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["rows = bản sao sâu của passengers<br/>n = len(rows)"]
    B --> C{"n < 2?"}
    C -- Có --> D[/"Trả về rows"/]
    C -- Không --> E["i = 1"]
    E --> F{"i < n?"}
    F -- Không --> D2[/"Trả về rows"/]
    F -- Có --> G["current = rows[i]<br/>current_key = khoa_xep(current)<br/>j = i - 1"]
    G --> H{"j >= 0 và khoa_xep(rows[j]) > current_key?"}
    H -- Có --> I["rows[j + 1] = rows[j]<br/>j = j - 1"]
    I --> H
    H -- Không --> J["rows[j + 1] = current<br/>i = i + 1"]
    J --> F
    D --> Z([Kết thúc])
    D2 --> Z
```

### 4.3. Chạy tay trên 6 khách mẫu

Ký hiệu mỗi khách là `Mã(khóa)`:

```
Ban đầu:
[VJ1001(2,-12,C), VJ1002(1,-2,A), VJ1003(2,-31,F),
 VJ1004(0,-18,B), VJ1005(2,-31,A), VJ1006(1,-1,C)]
```

#### Bước `i = 1`: chèn `VJ1002 (1, -2, A)`

- `j = 0`: khóa `VJ1001 = (2, -12, C) > (1, -2, A)` → đúng, dời `VJ1001` sang phải; `j = -1`.
- Hết `j`, chèn `VJ1002` vào vị trí `0`.

```
[VJ1002(1,-2,A), VJ1001(2,-12,C), VJ1003(2,-31,F),
 VJ1004(0,-18,B), VJ1005(2,-31,A), VJ1006(1,-1,C)]
```

#### Bước `i = 2`: chèn `VJ1003 (2, -31, F)`

- `j = 1`: khóa `VJ1001 = (2, -12, C) > (2, -31, F)` (cùng hạng 2, `-12 > -31`) → dời `VJ1001` sang phải; `j = 0`.
- `j = 0`: khóa `VJ1002 = (1, -2, A) > (2, -31, F)`? Không (`1 < 2`) → dừng.
- Chèn `VJ1003` vào vị trí `1`.

```
[VJ1002(1,-2,A), VJ1003(2,-31,F), VJ1001(2,-12,C),
 VJ1004(0,-18,B), VJ1005(2,-31,A), VJ1006(1,-1,C)]
```

#### Bước `i = 3`: chèn `VJ1004 (0, -18, B)`

- `j = 2`: `VJ1001 (2, -12, C) > (0, -18, B)` → dời sang phải; `j = 1`.
- `j = 1`: `VJ1003 (2, -31, F) > (0, -18, B)` → dời sang phải; `j = 0`.
- `j = 0`: `VJ1002 (1, -2, A) > (0, -18, B)` → dời sang phải; `j = -1`.
- Hết `j`, chèn `VJ1004` vào vị trí `0`.

```
[VJ1004(0,-18,B), VJ1002(1,-2,A), VJ1003(2,-31,F),
 VJ1001(2,-12,C), VJ1005(2,-31,A), VJ1006(1,-1,C)]
```

#### Bước `i = 4`: chèn `VJ1005 (2, -31, A)`

- `j = 3`: `VJ1001 (2, -12, C) > (2, -31, A)` (`-12 > -31`) → dời sang phải; `j = 2`.
- `j = 2`: `VJ1003 (2, -31, F) > (2, -31, A)` (cùng hạng, cùng hàng, `"F" > "A"`) → dời sang phải; `j = 1`.
- `j = 1`: `VJ1002 (1, -2, A) > (2, -31, A)`? Không (`1 < 2`) → dừng.
- Chèn `VJ1005` vào vị trí `2`.

```
[VJ1004(0,-18,B), VJ1002(1,-2,A), VJ1005(2,-31,A),
 VJ1003(2,-31,F), VJ1001(2,-12,C), VJ1006(1,-1,C)]
```

#### Bước `i = 5`: chèn `VJ1006 (1, -1, C)`

- `j = 4`: `VJ1001 (2, -12, C) > (1, -1, C)` → dời sang phải; `j = 3`.
- `j = 3`: `VJ1003 (2, -31, F) > (1, -1, C)` → dời sang phải; `j = 2`.
- `j = 2`: `VJ1005 (2, -31, A) > (1, -1, C)` → dời sang phải; `j = 1`.
- `j = 1`: `VJ1002 (1, -2, A) > (1, -1, C)`? Cùng hạng 1, so `-2 > -1`? Không (`-2 < -1`, tức hàng 2 lớn hơn hàng 1 nên đứng trước) → dừng.
- Chèn `VJ1006` vào vị trí `2`.

```
[VJ1004(0,-18,B), VJ1002(1,-2,A), VJ1006(1,-1,C),
 VJ1005(2,-31,A), VJ1003(2,-31,F), VJ1001(2,-12,C)]
```

Kết quả cuối cùng:

```
1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B
2. VJ1002 | SkyBoss | ghế 2A
3. VJ1006 | SkyBoss | ghế 1C
4. VJ1005 | Thường | ghế 31A
5. VJ1003 | Thường | ghế 31F
6. VJ1001 | Thường | ghế 12C
```

Đúng thứ tự màn hình mẫu; `passengers` gốc vẫn theo thứ tự check-in ban đầu.
