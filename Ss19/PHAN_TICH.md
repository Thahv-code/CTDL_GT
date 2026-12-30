# Phân tích lỗi: hai nút sắp xếp chuyến

## 1. by_price hiện tại: khóa và kết quả

`by_price` dùng khóa `lambda t: t[2]` (chỉ xét **giá**), xếp tăng dần.

| Chuyến | Giá | Khóa | Vị trí trong kết quả |
|---|---:|---:|---:|
| FT105 | 290 | 290 | 4 |
| FT103 | 250 | 250 | 1 |
| FT102 | 310 | 310 | 6 |
| FT108 | 290 | 290 | 5 |
| FT101 | 250 | 250 | 2 |
| FT110 | 275 | 275 | 3 |

Kết quả hiện tại: `FT103, FT101, FT110, FT105, FT108, FT102`.

Vì sao FT103 đứng trước FT101? Cả hai chuyến có cùng khóa `250` (cùng giá). `sorted`/`sort` của Python là **ổn định**: những phần tử có khóa bằng nhau giữ nguyên thứ tự xuất hiện trong list đầu vào. Trong list đầu vào (thứ tự mở bán), FT103 đứng trước FT101, nên FT103 vẫn đứng trước FT101. Thuật toán không hề so sánh giờ khởi hành — thứ tự ổn định ở đây là thứ tự mở bán, còn yêu cầu là giờ sớm trước (`05:30` của FT101 phải đứng trước `09:15` của FT103).

## 2. Lỗi làm mất thứ tự mở bán

Dòng làm mất thứ tự mở bán là dòng 3 trong `by_price`:

```python
trips.sort(key=lambda t: t[2])
```

`list.sort()` xếp **tại chỗ** (in-place), tức là nó thay đổi trực tiếp chính list `trips` được truyền vào. Sau đó `return trips` chỉ trả về cùng đối tượng list đã bị thay đổi thứ tự. Vì vậy sau khi gọi `by_price(trips)`, biến `trips` trong `main` cũng đã bị sắp xếp theo giá, nên dòng 23 in ra thứ tự đã bị đổi (`FT103, FT101, ...`) thay vì thứ tự mở bán ban đầu.

Cách đúng là dùng `sorted(trips, ...)`: `sorted` tạo list mới, không sửa list đầu vào.

## 3. Nếu viết return trips.sort(...)

`list.sort()` **trả về `None`** (không trả về list đã xếp). Nếu viết:

```python
return trips.sort(key=lambda t: (t[2], t[1]))
```

thì `by_price` trả về `None`. Dòng in đầu tiên gọi `codes(by_price(trips))`, tức `codes(None)`. Trong `codes`, biểu thức `", ".join(t[0] for t in trips)` cố duyệt `None` nên báo lỗi:

```
TypeError: 'NoneType' object is not iterable
```

Đồng thời list gốc vẫn bị sửa tại chỗ, nên thứ tự mở bán vẫn mất.

## 4. by_rating hiện tại: khóa và kết quả

`by_rating` dùng khóa `(t[3], t[2])` = `(điểm, giá)` và `reverse=True`, tức xếp giảm dần theo **cả tuple**.

| Chuyến | Điểm | Giá | Khóa `(điểm, giá)` | Vị trí sau khi đảo |
|---|---:|---:|---|---:|
| FT105 | 4.6 | 290 | (4.6, 290) | 4 |
| FT103 | 4.6 | 250 | (4.6, 250) | 6 |
| FT102 | 4.8 | 310 | (4.8, 310) | 2 |
| FT108 | 4.9 | 290 | (4.9, 290) | 1 |
| FT101 | 4.8 | 250 | (4.8, 250) | 3 |
| FT110 | 4.6 | 275 | (4.6, 275) | 5 |

Kết quả hiện tại: `FT108, FT102, FT101, FT105, FT110, FT103`.

Nhóm bằng điểm bị sai:

- Nhóm **4.8**: FT102 (310) đứng trước FT101 (250) — sai, phải là FT101 (250) trước FT102 (310).
- Nhóm **4.6**: FT105 (290), FT110 (275), FT103 (250) đang giảm dần theo giá — sai, phải là FT103 (250), FT110 (275), FT105 (290).

Nguyên nhân: `reverse=True` đảo chiều **toàn bộ tuple**, nên nó vừa giảm điểm (đúng) vừa giảm giá (sai, vì yêu cầu cùng điểm thì giá thấp trước).

## 5. Khóa đúng cho hai hàm

```python
def by_price(trips):
    # List mới: giá tăng dần, cùng giá thì giờ khởi hành sớm trước.
    return sorted(trips, key=lambda t: (t[2], t[1]))


def by_rating(trips):
    # List mới: điểm đánh giá giảm dần, cùng điểm thì giá thấp trước.
    return sorted(trips, key=lambda t: (-t[3], t[2]))
```

Giải thích:

- `by_price`: khóa `(giá, giờ khởi hành)`, xếp tăng dần. Giá là tiêu chí chính; cùng giá thì so giờ. Giờ dạng `"HH:MM"` có 2 chữ số nên so sánh chuỗi đúng thứ tự thời gian (`"05:30" < "09:15"`).
- `by_rating`: khóa `(-điểm, giá)`, xếp tăng dần, **không dùng `reverse`**. Vì điểm là số, đổi dấu thành `-điểm` thì xếp tăng dần `-4.9 < -4.8 < -4.6` tương đương điểm giảm dần `4.9 > 4.8 > 4.6`. Thành phần thứ hai `giá` giữ nguyên chiều tăng dần, nên cùng điểm thì giá thấp đứng trước. Nếu thêm `reverse=True` thì cả `-điểm` lẫn `giá` đều bị đảo, dẫn tới giá giảm dần (đúng lỗi cũ).

## 6. by_rating bằng hai lượt

Có thể dùng tính ổn định của `sorted`: xếp tiêu chí phụ trước (giá tăng dần), rồi xếp ổn định theo tiêu chí chính (điểm giảm dần).

```python
def by_rating_two_pass(trips):
    theo_gia = sorted(trips, key=lambda t: t[2])          # phụ: giá tăng dần
    return sorted(theo_gia, key=lambda t: t[3], reverse=True)  # chính: điểm giảm dần
```

Hoặc một dòng:

```python
sorted(sorted(trips, key=lambda t: t[2]), key=lambda t: t[3], reverse=True)
```

Lượt thứ hai có `reverse=True` nhưng chỉ khóa theo **một** thành phần là điểm, nên các chuyến cùng điểm giữ nguyên thứ tự giá tăng dần đã có từ lượt một.

Tự chạy trên dữ liệu sáu chuyến:

- Hai lượt: `FT108, FT101, FT102, FT103, FT110, FT105`
- Khóa tuple `(-t[3], t[2])`: `FT108, FT101, FT102, FT103, FT110, FT105`
- So sánh hai list: `True` (giống nhau).

## 7. Độ phức tạp

`sorted` của Python dùng Timsort (sắp xếp ổn định, kết hợp merge sort và insertion sort):

- Thời gian: `O(n log n)` trong trường hợp xấu nhất và trung bình; trường hợp tốt nhất khi list đã gần/đã sắp xếp là `O(n)`.
- Bộ nhớ phụ: `O(n)` (bộ nhớ tạm cho các run khi trộn và mảng khóa; ngoài ra `sorted` tạo list kết quả mới kích thước `O(n)`).
- `list.sort()` cũng `O(n log n)` thời gian và `O(n)` bộ nhớ phụ, nhưng xếp tại chỗ và trả về `None`.

## 8. Bộ dữ liệu thử

Đã tự chạy bằng Python (`by_price` và `by_rating`) trên bốn bộ dữ liệu; kết quả thực tế khớp mong đợi.

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa (thực tế) |
|---|---|---|
| List rỗng `[]` | `by_price` → `[]`; `by_rating` → `[]` | `by_price` → `[]`; `by_rating` → `[]` |
| Một chuyến `[("FT1", "08:00", 200, 4.5)]` | Cả hai hàm → `[("FT1", "08:00", 200, 4.5)]` | `by_price` → `[("FT1", "08:00", 200, 4.5)]`; `by_rating` → `[("FT1", "08:00", 200, 4.5)]` |
| Ba chuyến cùng giá khác giờ: `[("A","09:00",250,4.0), ("B","05:30",250,4.5), ("C","07:15",250,4.0)]` | `by_price` → `B, C, A` (giờ sớm trước); `by_rating` → `B, A, C` (B điểm 4.5; A, C cùng 4.0 và cùng giá nên giữ thứ tự mở bán A trước C) | `by_price` → `B, C, A`; `by_rating` → `B, A, C` |
| Ba chuyến cùng điểm khác giá: `[("A","08:00",300,4.5), ("B","09:00",150,4.5), ("C","10:00",220,4.5)]` | `by_price` → `B, C, A` (giá tăng dần); `by_rating` → `B, C, A` (cùng điểm 4.5, giá thấp trước) | `by_price` → `B, C, A`; `by_rating` → `B, C, A` |

Kết quả chạy chương trình:

```
Giá thấp đến cao: FT101, FT103, FT110, FT108, FT105, FT102
Đánh giá cao nhất: FT108, FT101, FT102, FT103, FT110, FT105
Thứ tự mở bán: FT105, FT103, FT102, FT108, FT101, FT110
```

Kết quả `pytest -q`: `4 passed`.
