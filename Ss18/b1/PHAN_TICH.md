# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 0. Cấu trúc dữ liệu

`shows` là list các suất chiếu, mỗi suất là một list 4 phần tử theo đúng thứ tự:

```python
shows = [
    ["S1", "Mắt Biếc 2", "19:30", 42],
    ["S2", "Lật Mặt 8", "09:15", 120],
    ["S3", "Mắt Biếc 2", "14:00", 5],
    ["S4", "Hoạt hình Tí Hon", "10:45", 0],
    ["S5", "Lật Mặt 8", "21:50", 42],
]
#       [mã,   tên phim,      giờ,     số ghế trống]
```

- Mã suất được chuẩn hóa khi nhập: bỏ khoảng trắng hai đầu, viết hoa (`s6` → `S6`). Mọi so sánh mã đều không phân biệt hoa thường.
- Giờ chiếu luôn ở dạng `HH:MM` (đủ 2 chữ số giờ và 2 chữ số phút), nên so sánh chuỗi cho đúng thứ tự thời gian.
- `shows` là **lịch gốc**: chỉ `add_show` và `book` được sửa trực tiếp (thêm suất, trừ ghế). `sort_shows` luôn làm việc trên bản sao nên xem lịch không làm đổi thứ tự gốc.

## 1. Input / Output

### 1.1. Bảng theo chức năng chương trình (`main.py`)

| Chức năng | Dữ liệu nhập | Kết quả in ra khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem suất chiếu → `1` (theo giờ) | Lựa chọn `1`; lựa chọn menu phụ `1` | Mỗi suất một dòng `mã \| giờ \| tên phim \| <số> ghế trống` (hoặc `Hết vé` khi 0 ghế), cuối cùng `(xếp xong sau <k> lượt)`; thứ tự giờ tăng dần, cùng giờ theo mã | Menu phụ khác `1`/`2`: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`; không in danh sách, quay lại menu chính |
| 1. Xem suất chiếu → `2` (theo ghế trống) | Lựa chọn `1`; lựa chọn menu phụ `2` | Như trên nhưng thứ tự ghế trống giảm dần, cùng số ghế theo mã | Như trên |
| 2. Thêm suất chiếu | Lựa chọn `2`; mã suất; tên phim; giờ `HH:MM`; số ghế | `Đã thêm suất <MÃ>` (mã viết hoa); suất mới được thêm vào cuối `shows` | In `Lỗi: <thông báo>` tương ứng (xem bảng hàm); không thêm suất, `shows` không đổi |
| 3. Đặt vé | Lựa chọn `3`; mã suất; số vé | `Đặt vé thành công. Còn <k> ghế`; số ghế của suất giảm đi đúng số vé | `Lỗi: Số vé phải từ 1 đến 10`; `Lỗi: Suất <MÃ> chỉ còn <k> ghế`; `Lỗi: Không có suất <MÃ>`; số ghế không đổi |
| 4. Thoát | Lựa chọn `4` | `Tạm biệt!` rồi kết thúc chương trình | — |
| Menu chính sai | Ví dụ `x`, `5`, chuỗi rỗng | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi in lại menu chính |

### 1.2. Bảng theo hàm nghiệp vụ (`suat_chieu.py`)

| Hàm | Input | Output hợp lệ | Lỗi / bẫy (`ValueError`) |
|---|---|---|---|
| `check_time(text)` | Chuỗi giờ, có thể có khoảng trắng hai đầu | Chuỗi `HH:MM` đã bỏ khoảng trắng; `" 08:00 "` → `"08:00"`, `"23:59"` → `"23:59"` | `Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59` với `"07:59"`, `"24:00"`, `"9:15"`, `"09:60"`, `"09-15"`, `"ab:cd"`, `""` (Bẫy 3) |
| `find_show(shows, code)` | List `shows`; mã suất (không phân biệt hoa thường, có thể có khoảng trắng) | Trả về chính list suất tìm thấy (tham chiếu để `book` trừ ghế); `"s3"` → suất `["S3", ...]` | `Không có suất <MÃ>` (mã đã viết hoa); `"s9"` → `Không có suất S9` |
| `add_show(shows, code, film, time_text, seats_text)` | List `shows`; mã; tên phim; chuỗi giờ; chuỗi số ghế | Chuẩn hóa mã thành chữ hoa, tên phim bỏ khoảng trắng hai đầu, giờ qua `check_time`, ghế là số nguyên; thêm `[MÃ, tên, giờ, ghế]` vào cuối `shows` và trả mã; `("s6", " Thám tử Kiên ", "16:20", "80")` → `"S6"`, thêm `["S6", "Thám tử Kiên", "16:20", 80]` | `Mã suất trống hoặc đã có: <MÃ>` khi mã rỗng hoặc trùng (kể cả khác hoa thường: `"s1"` → `... S1`); `Tên phim không được để trống`; lỗi của `check_time`; `Số ghế phải là số nguyên từ 0 đến 200` khi không phải số nguyên hoặc ngoài 0–200 (ví dụ `201`, `-1`, `x`, `5.5`, `""`). Có lỗi thì `shows` không đổi |
| `sort_shows(shows, mode)` | List `shows`; `mode = "gio"` hoặc `"ghe"` | `(list_mới, số_lượt)`: bản sao sâu đã xếp; `"gio"` giờ tăng dần, `"ghe"` ghế giảm dần, cùng khóa thì mã tăng dần. `shows` gốc không đổi. `shows` rỗng → `([], 0)` | `mode` khác `"gio"`/`"ghe"`: `Cách xếp không hợp lệ` (chương trình chỉ truyền hai giá trị hợp lệ) |
| `book(shows, code, qty_text)` | List `shows`; mã suất (không phân biệt hoa thường); chuỗi số vé | Số vé nguyên 1–10 và không vượt quá ghế trống: trừ ghế của suất trong `shows`, trả số ghế còn lại. `book(s, "s3", "5")` khi S3 còn 5 ghế → `0`, S3 thành 0 ghế | `Không có suất <MÃ>` nếu mã không tồn tại; `Số vé phải từ 1 đến 10` với `"0"`, `"11"`, `"x"`, `"-1"`, `""`; `Suất <MÃ> chỉ còn <k> ghế` khi `số vé > ghế trống` (kể cả vé hết: `Suất S3 chỉ còn 0 ghế`). Mọi lỗi đều không đổi số ghế (Bẫy 4) |

### 1.3. Các bẫy dữ liệu và cách xử lý

- **Bẫy 1 — Cùng khóa:** `truoc_theo_ghe` so số ghế giảm dần, khi bằng nhau mới so mã tăng dần. `S1` và `S5` cùng 42 ghế nên `"S1" < "S5"` → `S1` đứng trước `S5`. Tương tự `truoc_theo_gio` cùng giờ thì theo mã.
- **Bẫy 2 — Dừng sớm:** `sort_shows` đếm `so_luot` mỗi vòng ngoài đã chạy và chỉ thoát khi hết một lượt mà `co_doi = False`. Lịch đã xếp: lượt 1 không đổi chỗ → trả `1` lượt. Lịch lệch một cặp kề nhau: lượt 1 có đổi chỗ (`co_doi = True`), lượt 2 không đổi chỗ → trả `2` lượt. List rỗng hoặc 1 phần tử: `0` lượt.
- **Bẫy 3 — Giờ sai:** `check_time` kiểm tra chuỗi khớp đúng mẫu `[0-9]{2}:[0-9]{2}` (bắt buộc đủ 2 chữ số, đúng dấu `:`, chỉ chữ số) rồi mới kiểm tra giờ 08–23 và phút 00–59. Vì vậy `07:59`, `24:00`, `9:15`, `09:60`, `09-15`, `ab:cd`, chuỗi rỗng đều bị từ chối với cùng thông báo.
- **Bẫy 4 — Đặt quá số ghế:** `book` kiểm tra số vé và số ghế trống trước khi trừ; mọi trường hợp lỗi (suất hết vé, quá số ghế, 0/11 vé, mã không có) đều ném lỗi trước dòng `show[3] -= so_ve`, nên số ghế giữ nguyên.
- **Bẫy 5 — Không sửa lịch gốc:** `sort_shows` tạo bản sao sâu `rows = [list(show) for show in shows]` rồi chỉ đổi chỗ trên `rows`. Xem theo giờ rồi xem theo ghế liên tiếp vẫn không đổi `shows`; không dùng `sort()` hay `sorted()`, chỉ Bubble sort tự viết.

## 2. Luồng chương trình

### 2.1. Menu chính (`main.py`)

```
shows = make_shows()                  # lịch gốc giữ nguyên thứ tự nhập
lặp mãi:
    show_menu()                       # in tiêu đề và 4 chức năng
    lua_chon = nhập "Chọn chức năng (1-4): ", bỏ khoảng trắng
    nếu lua_chon == "1":
        in "1. Theo giờ chiếu"
        in "2. Theo ghế trống"
        cach_xep = nhập "Xếp theo (1-2): ", bỏ khoảng trắng
        nếu cach_xep == "1": mode = "gio"
        ngược lại nếu cach_xep == "2": mode = "ghe"
        ngược lại:
            in "Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2."
            quay lại đầu vòng lặp
        rows, so_luot = sort_shows(shows, mode)
        với mỗi show trong rows:
            nếu show[3] == 0: in "<mã> | <giờ> | <tên> | Hết vé"
            ngược lại:        in "<mã> | <giờ> | <tên> | <ghế> ghế trống"
        in "(xếp xong sau <so_luot> lượt)"
    ngược lại nếu lua_chon == "2":
        ma = nhập "Mã suất: "
        ten = nhập "Tên phim: "
        gio = nhập "Giờ chiếu (HH:MM): "
        ghe = nhập "Số ghế trống: "
        thử:
            ma_moi = add_show(shows, ma, ten, gio, ghe)
        lỗi ValueError e: in "Lỗi: <e>"
        thành công: in "Đã thêm suất <ma_moi>"
    ngược lại nếu lua_chon == "3":
        ma = nhập "Mã suất: "
        so_ve = nhập "Số vé: "
        thử:
            con_lai = book(shows, ma, so_ve)
        lỗi ValueError e: in "Lỗi: <e>"
        thành công: in "Đặt vé thành công. Còn <con_lai> ghế"
    ngược lại nếu lua_chon == "4":
        in "Tạm biệt!"
        thoát vòng lặp
    ngược lại:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

Mọi lỗi dữ liệu đều được bắt bằng `except ValueError` và in `Lỗi: ...`; sau đó vòng lặp tiếp tục in lại menu chính, không dừng chương trình. Menu phụ sai cũng chỉ in thông báo rồi quay lại menu chính.

### 2.2. Các hàm nghiệp vụ (`suat_chieu.py`)

```
check_time(text):
    time_text = text bỏ khoảng trắng hai đầu
    nếu time_text không khớp mẫu 2 chữ số + ":" + 2 chữ số:
        ném ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour = int(2 chữ số đầu); minute = int(2 chữ số cuối)
    nếu hour < 8 hoặc hour > 23 hoặc minute > 59:
        ném ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    trả time_text

find_show(shows, code):
    ma_suat = code bỏ khoảng trắng, viết hoa
    với mỗi show trong shows:
        nếu show[0] viết hoa == ma_suat:
            trả show
    ném ValueError("Không có suất " + ma_suat)

add_show(shows, code, film, time_text, seats_text):
    ma_suat = code bỏ khoảng trắng, viết hoa
    nếu ma_suat rỗng hoặc đã có suất mang mã ma_suat:
        ném ValueError("Mã suất trống hoặc đã có: " + ma_suat)
    ten_phim = film bỏ khoảng trắng hai đầu
    nếu ten_phim rỗng:
        ném ValueError("Tên phim không được để trống")
    gio_chieu = check_time(time_text)
    so_ghe = đổi seats_text thành số nguyên (chỉ nhận chữ số, có thể có dấu)
    nếu không đổi được hoặc so_ghe < 0 hoặc so_ghe > 200:
        ném ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    thêm [ma_suat, ten_phim, gio_chieu, so_ghe] vào cuối shows
    trả ma_suat

book(shows, code, qty_text):
    show = find_show(shows, code)     # mã không có thì báo lỗi tại đây
    so_ve = đổi qty_text thành số nguyên
    nếu không đổi được hoặc so_ve < 1 hoặc so_ve > 10:
        ném ValueError("Số vé phải từ 1 đến 10")
    nếu so_ve > show[3]:
        ném ValueError("Suất " + mã viết hoa + " chỉ còn " + show[3] + " ghế")
    show[3] = show[3] - so_ve
    trả show[3]
```

## 3. Hàm "suất a đứng trước suất b" cho hai cách xếp

Hai hàm dưới đây trả về `True` khi và chỉ khi suất `a` phải đứng trước suất `b` trong danh sách đã xếp. Bubble sort sẽ đổi chỗ hai phần tử kề nhau khi phần tử đứng sau phải đứng trước phần tử đứng trước, tức khi `truoc(sau, truoc)` là `True`.

### 3.1. Xếp theo giờ chiếu tăng dần

```python
def truoc_theo_gio(a, b):
    return (a[2], a[0].upper()) < (b[2], b[0].upper())
```

- So khóa chính là giờ `a[2]` với `b[2]`: giờ nhỏ hơn đứng trước. Vì giờ luôn có dạng `HH:MM` đủ 2 chữ số nên so chuỗi cho cùng kết quả với so thời gian.
- Cùng giờ thì so mã `a[0]` với `b[0]` theo thứ tự tăng dần (không phân biệt hoa thường).
- Ví dụ: `S2 (09:15)` trước `S4 (10:45)`; `S1 (19:30)` trước `S5 (21:50)`; nếu hai suất cùng `14:00` thì `S3` trước `S7`.

### 3.2. Xếp theo ghế trống giảm dần

```python
def truoc_theo_ghe(a, b):
    if a[3] != b[3]:
        return a[3] > b[3]
    return a[0].upper() < b[0].upper()
```

- So khóa chính là số ghế trống `a[3]` với `b[3]`: nhiều ghế hơn đứng trước (`>`).
- Cùng số ghế thì so mã tăng dần: `S1` đứng trước `S5` vì cùng 42 ghế và `"S1" < "S5"` (Bẫy 1).
- Ví dụ: `S2 (120)` trước `S1 (42)` trước `S5 (42)` trước `S3 (5)` trước `S4 (0)`.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### 4.1. Giải thuật từng bước

1. Chọn hàm so sánh `dung_truoc` theo `mode` (`"gio"` → `truoc_theo_gio`, `"ghe"` → `truoc_theo_ghe`).
2. Sao chép sâu `shows` thành `rows = [list(show) for show in shows]`; đặt `n = len(rows)`.
3. Nếu `n < 2` thì trả `(rows, 0)` vì không có cặp kề nhau nào để so sánh.
4. Đặt `so_luot = 0`.
5. Lặp `i` từ `0` đến `n - 2` (tối đa `n - 1` lượt):
   - Đặt cờ `co_doi = False`.
   - Lặp `j` từ `0` đến `n - 2 - i` (bỏ qua `i` phần tử cuối đã đúng vị trí):
     - Nếu `dung_truoc(rows[j + 1], rows[j])` là `True` (cặp kề nhau nghịch thứ tự): đổi chỗ `rows[j]` và `rows[j + 1]`, đặt `co_doi = True`.
   - Tăng `so_luot` thêm 1.
   - Nếu `co_doi` vẫn là `False` (cả lượt không có lần đổi chỗ nào): dừng sớm, thoát vòng lặp.
6. Trả `(rows, so_luot)`.

### 4.2. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["rows = bản sao sâu của shows<br/>n = len(rows)"]
    B --> C{"n < 2?"}
    C -- Có --> D[/"Trả về (rows, 0)"/]
    C -- Không --> E["so_luot = 0<br/>i = 0"]
    E --> F["co_doi = False<br/>j = 0"]
    F --> G{"j < n - 1 - i?"}
    G -- Có --> H{"truoc(rows[j + 1], rows[j])?"}
    H -- Có --> I["đổi chỗ rows[j], rows[j + 1]<br/>co_doi = True"]
    H -- Không --> J["j = j + 1"]
    I --> J
    J --> G
    G -- Không --> K["so_luot = so_luot + 1"]
    K --> L{"co_doi?"}
    L -- Không --> M[/"Trả về (rows, so_luot)"/]
    L -- Có --> N{"i < n - 2?"}
    N -- Có --> O["i = i + 1"]
    O --> F
    N -- Không --> M
    D --> Z([Kết thúc])
    M --> Z
```

### 4.3. Chạy tay xếp theo giờ trên 5 suất mẫu

Danh sách ban đầu (đúng thứ tự `make_shows()`):

```
[S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)]
```

Với `mode = "gio"`, `dung_truoc = truoc_theo_gio`, `n = 5`; vòng ngoài tối đa `n - 1 = 4` lượt. Trong mỗi lượt, `j` chạy từ `0` đến `n - 2 - i`.

#### Lượt 1 (`i = 0`, `j = 0..3`, bắt đầu `co_doi = False`)

| `j` | Cặp so sánh | `truoc(sau, trước)` | Hành động | List sau bước | `co_doi` |
|---:|---|---|---|---|---|
| 0 | `S1(19:30)` với `S2(09:15)` | `09:15 < 19:30` → True | Đổi chỗ | `[S2, S1, S3, S4, S5]` | True |
| 1 | `S1(19:30)` với `S3(14:00)` | `14:00 < 19:30` → True | Đổi chỗ | `[S2, S3, S1, S4, S5]` | True |
| 2 | `S1(19:30)` với `S4(10:45)` | `10:45 < 19:30` → True | Đổi chỗ | `[S2, S3, S4, S1, S5]` | True |
| 3 | `S1(19:30)` với `S5(21:50)` | `21:50 < 19:30` → False | Không đổi chỗ | `[S2, S3, S4, S1, S5]` | True |

Cuối lượt 1: list `[S2(09:15), S3(14:00), S4(10:45), S1(19:30), S5(21:50)]`, cờ `co_doi = True`, `so_luot = 1` → tiếp tục. `S5 (21:50)` đã về đúng vị trí cuối.

#### Lượt 2 (`i = 1`, `j = 0..2`, bắt đầu `co_doi = False`)

| `j` | Cặp so sánh | `truoc(sau, trước)` | Hành động | List sau bước | `co_doi` |
|---:|---|---|---|---|---|
| 0 | `S2(09:15)` với `S3(14:00)` | `14:00 < 09:15` → False | Không đổi chỗ | `[S2, S3, S4, S1, S5]` | False |
| 1 | `S3(14:00)` với `S4(10:45)` | `10:45 < 14:00` → True | Đổi chỗ | `[S2, S4, S3, S1, S5]` | True |
| 2 | `S3(14:00)` với `S1(19:30)` | `19:30 < 14:00` → False | Không đổi chỗ | `[S2, S4, S3, S1, S5]` | True |

Cuối lượt 2: list `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]`, cờ `co_doi = True`, `so_luot = 2` → tiếp tục. Hai vị trí cuối `S1 (19:30)`, `S5 (21:50)` đã đúng vị trí.

#### Lượt 3 (`i = 2`, `j = 0..1`, bắt đầu `co_doi = False`)

| `j` | Cặp so sánh | `truoc(sau, trước)` | Hành động | List sau bước | `co_doi` |
|---:|---|---|---|---|---|
| 0 | `S2(09:15)` với `S4(10:45)` | `10:45 < 09:15` → False | Không đổi chỗ | `[S2, S4, S3, S1, S5]` | False |
| 1 | `S4(10:45)` với `S3(14:00)` | `14:00 < 10:45` → False | Không đổi chỗ | `[S2, S4, S3, S1, S5]` | False |

Cuối lượt 3: list giữ nguyên `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]`, cờ `co_doi = False`, `so_luot = 3` → dừng sớm. Kết quả trả về `(rows, 3)`.

Kết quả in ra đúng màn hình mẫu:

```
S2 | 09:15 | Lật Mặt 8 | 120 ghế trống
S4 | 10:45 | Hoạt hình Tí Hon | Hết vé
S3 | 14:00 | Mắt Biếc 2 | 5 ghế trống
S1 | 19:30 | Mắt Biếc 2 | 42 ghế trống
S5 | 21:50 | Lật Mặt 8 | 42 ghế trống
(xếp xong sau 3 lượt)
```

#### Vì sao lượt 3 không đổi chỗ mà vẫn phải chạy?

- Sau lượt 2, cờ `co_doi` vẫn là `True` vì lượt 2 có đổi chỗ `S3` và `S4`. Cờ này chỉ cho biết "lượt vừa rồi có xáo trộn", **không** chứng minh phần đầu danh sách đã xếp đúng.
- Bubble sort chỉ đảm bảo các phần tử lớn nhất đã về cuối sau mỗi lượt; phần còn lại (đoạn `j = 0..n-2-i`) có thể vẫn còn cặp kề nhau nghịch thứ tự. Muốn biết chắc chắn danh sách đã xếp xong, phải chạy hết một lượt quét qua các cặp kề nhau trong đoạn chưa xếp và thấy **không có lần đổi chỗ nào** (`co_doi = False`).
- Vì vậy lượt 3 là lượt "kiểm tra": nó so `S2` với `S4` và `S4` với `S3`, thấy đều đúng thứ tự nên cờ ở lại `False` và thuật toán mới được phép dừng. Nếu dừng ngay sau lượt 2 chỉ vì nghĩ danh sách đã xếp thì trong trường hợp tổng quát có thể bỏ sót cặp nghịch thứ tự ở phía trước.
- Cơ chế cờ dừng sớm thể hiện đúng ở hai trường hợp trong đề:
  - Lịch đã xếp: lượt 1 không đổi chỗ → `co_doi = False` → trả `1` lượt.
  - Lịch chỉ lệch một cặp kề nhau (ví dụ đổi chỗ `S4` và `S3` trong danh sách đã xếp): lượt 1 sửa cặp đó (`co_doi = True`), lượt 2 quét kiểm tra không đổi chỗ (`co_doi = False`) → trả `2` lượt.
- `so_luot` đếm **số lượt vòng ngoài đã thực sự chạy**, nên lượt kiểm tra không đổi chỗ vẫn được tính là 1 lượt; list rỗng hoặc 1 phần tử không có cặp nào để so nên trả `0` lượt.

#### Chạy tay xếp theo ghế trống (đối chiếu nhanh)

Với `mode = "ghe"`, khóa là số ghế giảm dần, cùng ghế theo mã:

- Ban đầu: `[S1(42), S2(120), S3(5), S4(0), S5(42)]`.
- Lượt 1 (`j = 0..3`, cờ `co_doi = False`):
  - `j = 0`: `S2(120)` phải đứng trước `S1(42)` → đổi chỗ → `[S2, S1, S3, S4, S5]`, cờ `True`.
  - `j = 1`: `S1(42)` đứng trước `S3(5)` đúng → không đổi.
  - `j = 2`: `S3(5)` đứng trước `S4(0)` đúng → không đổi.
  - `j = 3`: `S5(42)` phải đứng trước `S4(0)` → đổi chỗ → `[S2, S1, S3, S5, S4]`, cờ `True`.
  - Cuối lượt 1: `[S2(120), S1(42), S3(5), S5(42), S4(0)]`, cờ `True`, `so_luot = 1`.
- Lượt 2 (`j = 0..2`, cờ `co_doi = False`):
  - `j = 0`: `S2(120)` trước `S1(42)` đúng → không đổi.
  - `j = 1`: `S1(42)` trước `S3(5)` đúng → không đổi.
  - `j = 2`: `S5(42)` phải đứng trước `S3(5)` → đổi chỗ → `[S2, S1, S5, S3, S4]`, cờ `True`.
  - Cuối lượt 2: `[S2(120), S1(42), S5(42), S3(5), S4(0)]`, cờ `True`, `so_luot = 2`.
- Lượt 3 (`j = 0..1`, cờ `co_doi = False`):
  - `j = 0`: `S2(120)` trước `S1(42)` đúng → không đổi.
  - `j = 1`: `S1(42)` và `S5(42)` cùng 42 ghế, `"S1" < "S5"` nên `S1` đứng trước `S5` đúng → không đổi.
  - Cuối lượt 3: list không đổi, cờ `False`, `so_luot = 3` → dừng.

Kết quả: `[S2(120), S1(42), S5(42), S3(5), S4(0)]`, đúng `S1` trước `S5` khi cùng 42 ghế, và dừng sau 3 lượt như màn hình mẫu.
