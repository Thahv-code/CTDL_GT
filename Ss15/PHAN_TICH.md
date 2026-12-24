# Phân tích lỗi: làm sạch mã khuyến mãi

## 1. Chạy tay kịch bản (mã hiện tại)

Chạy `python ma_khuyen_mai.py` ba lần với mã hiện tại (mỗi lần dừng ở bước "Đợt lớn" vì hàm cũ chạy quá chậm, chỉ ghi hai dòng đầu):

```
Lần 1:
Sau khi làm sạch: ['', 'XANH50', 'GIAM20', 'Giam20', 'SANBAY', 'xanhtet']
Mã mới: ['MUAXUAN', 'giam20', 'DEMMUA', 'SANBAY']

Lần 2:
Sau khi làm sạch: ['', 'Giam20', 'SANBAY', 'xanhtet', 'XANH50', 'GIAM20']
Mã mới: ['MUAXUAN', 'DEMMUA', 'SANBAY', 'giam20']

Lần 3:
Sau khi làm sạch: ['', 'GIAM20', 'XANH50', 'xanhtet', 'Giam20', 'SANBAY']
Mã mới: ['MUAXUAN', 'giam20', 'SANBAY', 'DEMMUA']
```

Kết quả mỗi lần một khác, không lần nào giống đặc tả: đợt ví dụ đúng phải là `['XANH50', 'XANHTET', 'GIAM20', 'SANBAY']`.

Chạy tay `clean_codes` của mã hiện tại trên đợt ví dụ `["XANH50", " xanhtet ", "GIAM20", "", "XANH50", "Giam20 ", "SANBAY", "   "]`:

```python
return list(set(code.strip() for code in codes))
# set sau khi sinh: {'', 'XANH50', 'GIAM20', 'Giam20', 'SANBAY', 'xanhtet'}
# list in ra (một lần chạy): ['', 'XANH50', 'GIAM20', 'Giam20', 'SANBAY', 'xanhtet']
```

| Mã đầu vào | Sau khi `strip()` (mã cũ chưa `upper()`) | Mã đúng theo đặc tả | Vì sao mã cũ sai |
|---|---|---|---|
| `"XANH50"` | `"XANH50"` | `XANH50` | Giữ được mã nhưng vị trí bị xáo trộn do set |
| `" xanhtet "` | `"xanhtet"` | `XANHTET` | Không đổi sang chữ in hoa |
| `"GIAM20"` | `"GIAM20"` | `GIAM20` | Giữ được mã nhưng vị trí bị xáo trộn do set |
| `""` | `""` | (bỏ) | Không lọc mã rỗng nên `""` vẫn nằm trong set |
| `"XANH50"` | `"XANH50"` | (trùng, bỏ) | Set đã loại trùng đúng trường hợp này |
| `"Giam20 "` | `"Giam20"` | `GIAM20` | Không `upper()` nên `"Giam20"` là phần tử khác `"GIAM20"`, không bị loại trùng |
| `"SANBAY"` | `"SANBAY"` | `SANBAY` | Giữ được mã nhưng vị trí bị xáo trộn do set |
| `"   "` | `""` | (bỏ) | Sau `strip()` thành `""` nhưng vẫn được đưa vào set |

Các lỗi chính của mã cũ:

- Không đổi chữ hoa trước khi loại trùng nên `GIAM20` và `Giam20` cùng tồn tại (khách dùng được hai lần một ưu đãi).
- Không bỏ mã rỗng sau khi `strip()` nên `""` hiện trên ứng dụng.
- Dùng `list(set(...))` nên không giữ được thứ tự xuất hiện đầu tiên.

## 2. Thứ tự của set giữa các lần chạy

Thứ tự **không giống nhau** giữa ba lần chạy (xem ba dòng "Sau khi làm sạch" ở mục 1: `''` luôn đứng đầu trong ba lần này nhưng các mã sau đó đổi chỗ mỗi lần; ví dụ `XANH50` lần 1 đứng thứ hai, lần 3 đứng thứ ba).

Nguyên nhân (Lesson 01): `set` được cài đặt bằng bảng băm. Khi thêm chuỗi vào set, Python tính `hash(code)` để chọn vị trí (bucket) lưu phần tử. Với `str`, Python bật ngẫu nhiên hóa băm (hash randomization) mặc định: mỗi tiến trình có một `PYTHONHASHSEED` ngẫu nhiên khác nhau, nên cùng một chuỗi có giá trị `hash()` khác nhau giữa các lần chạy. Do đó thứ tự các bucket khi duyệt set (và `list(set(...))`) khác nhau giữa các lần chạy. Ngay cả trong cùng một tiến trình, thứ tự đó chỉ ổn định nếu không thêm/xóa phần tử làm thay đổi kích thước bảng băm.

Vì vậy không được dùng `list(set(...))` khi đặc tả yêu cầu "giữ thứ tự xuất hiện lần đầu".

## 3. Thiết kế set đã gặp + list kết quả (chạy tay)

Thiết kế:

```python
def clean_codes(codes):
    seen = set()        # các mã đã gặp, đã chuẩn hóa
    result = []         # kết quả, giữ thứ tự xuất hiện lần đầu
    for code in codes:
        normalized = code.strip().upper()
        if normalized and normalized not in seen:
            seen.add(normalized)
            result.append(normalized)
    return result
```

Chạy tay trên đợt ví dụ:

| Bước | Mã đầu vào | Sau `strip().upper()` | Hành động | `seen` sau bước | `result` sau bước |
|---|---|---|---|---|---|
| 1 | `"XANH50"` | `"XANH50"` | Thêm vào `seen`, nối vào `result` | `{'XANH50'}` | `['XANH50']` |
| 2 | `" xanhtet "` | `"XANHTET"` | Thêm vào `seen`, nối vào `result` | `{'XANH50', 'XANHTET'}` | `['XANH50', 'XANHTET']` |
| 3 | `"GIAM20"` | `"GIAM20"` | Thêm vào `seen`, nối vào `result` | `{'XANH50', 'XANHTET', 'GIAM20'}` | `['XANH50', 'XANHTET', 'GIAM20']` |
| 4 | `""` | `""` | Rỗng → bỏ qua | `{'XANH50', 'XANHTET', 'GIAM20'}` | `['XANH50', 'XANHTET', 'GIAM20']` |
| 5 | `"XANH50"` | `"XANH50"` | Đã có trong `seen` → bỏ qua | `{'XANH50', 'XANHTET', 'GIAM20'}` | `['XANH50', 'XANHTET', 'GIAM20']` |
| 6 | `"Giam20 "` | `"GIAM20"` | Đã có trong `seen` (nhờ `upper()`) → bỏ qua | `{'XANH50', 'XANHTET', 'GIAM20'}` | `['XANH50', 'XANHTET', 'GIAM20']` |
| 7 | `"SANBAY"` | `"SANBAY"` | Thêm vào `seen`, nối vào `result` | `{'XANH50', 'XANHTET', 'GIAM20', 'SANBAY'}` | `['XANH50', 'XANHTET', 'GIAM20', 'SANBAY']` |
| 8 | `"   "` | `""` | Rỗng → bỏ qua | `{'XANH50', 'XANHTET', 'GIAM20', 'SANBAY'}` | `['XANH50', 'XANHTET', 'GIAM20', 'SANBAY']` |

Kết quả cuối: `['XANH50', 'XANHTET', 'GIAM20', 'SANBAY']` — đúng đặc tả, giữ đúng thứ tự xuất hiện lần đầu.

## 4. Chi phí của new_codes

Mã cũ:

```python
old = clean_codes(existing)
return [code for code in clean_codes(incoming) if code not in old]
```

- `old` là một `list` có `m` phần tử. Kiểm tra `code not in old` trên list là tìm tuần tự (linear search): duyệt lần lượt từng phần tử và so sánh chuỗi, tốn tối đa `m` bước so sánh, trung bình khoảng `m/2` bước (khi không có mặt) — tức **O(m)** cho một lần kiểm tra.
- Với `n` mã mới (sau khi làm sạch), vòng lặp kiểm tra `n` lần → **O(n·m)**.
- Riêng bước `clean_codes(existing)` và `clean_codes(incoming)` dùng set nên tốn trung bình O(m) và O(n), không đáng kể so với O(n·m).
- **Cả hàm cũ: O(m + n + n·m) = O(n·m)** (trung bình). Với m = n = 20.000 thì khoảng 400 triệu phép so sánh chuỗi, nên rất chậm (xem mục 5); với 60.000 thì gần như treo.

Cách sửa:

```python
old = set(clean_codes(existing))                       # O(m) trung bình để làm sạch, O(m) để tạo set
return [code for code in clean_codes(incoming)         # O(n) trung bình
        if code not in old]                            # O(1) trung bình mỗi lần tra set
```

- Đổi `old` sang `set` **một lần** trước vòng lặp: chi phí O(m) trung bình.
- Mỗi lần `code not in old` trên set là O(1) trung bình (bảng băm), nên cả vòng lọc là O(n) trung bình.
- Làm sạch `incoming` là O(n) trung bình.
- **Cả hàm sau khi sửa: O(m + n) trung bình** (và O(m + n) bộ nhớ phụ).

## 5. Số đo khi kích thước gấp đôi

Cấu hình đo: Python 3.15.2 trên Windows, `m = n = 5.000 / 10.000 / 20.000`, `existing = ["M%06d" % i for i in range(m)]`, `incoming = ["M%06d" % i for i in range(n // 2, n + n // 2)]` (một nửa trùng như kịch bản). Mỗi mức chạy lặp 3 lần (mã cũ) / 5 lần (mã mới), lấy **trung vị**:

| m = n | `new_codes` cũ (giây) | Tỉ lệ khi gấp đôi | `new_codes` mới (giây) | Tỉ lệ khi gấp đôi | Số mã mới trả về |
|---:|---:|---:|---:|---:|---:|
| 5.000 | 0,3251 | — | 0,0021 | — | 2.500 |
| 10.000 | 1,3603 | 4,2 lần | 0,0064 | 3,0 lần | 5.000 |
| 20.000 | 6,9241 | 5,1 lần | 0,0152 | 2,4 lần | 10.000 |

Nhận xét:

- Mã cũ: khi kích thước gấp đôi, thời gian tăng khoảng **4–5 lần**, đúng với chi phí O(n·m): gấp đôi cả `n` và `m` làm `n·m` tăng gấp 4 (tỉ lệ > 4 do chi phí bộ nhớ/cache khi list dài). Với 60.000 mã mỗi bên, `n·m` gấp 9 lần mức 20.000 nên thời gian ước tính hàng chục giây đến hàng phút, không đạt yêu cầu dưới 2 giây.
- Mã mới: khi kích thước gấp đôi, thời gian tăng khoảng **2–3 lần** (gần tuyến tính O(m + n); ở mức mili giây nên độ nhiễu đo lớn, 2,4–3,0 lần thay vì lý tưởng 2 lần). Đợt 60.000 mã mỗi bên (đo riêng `new_codes` trong kịch bản `ma_khuyen_mai.py`) chạy xong trong khoảng 0,075 giây, đạt yêu cầu dưới 2 giây; 5 test `pytest -q` đều xanh.

## 6. Vì sao không sắp xếp

Sắp xếp kết quả của set theo bảng chữ cái sẽ **làm mất thứ tự xuất hiện ban đầu** — thứ tự này là nghiệp vụ bắt buộc (thứ tự hiển thị mã trên ứng dụng của khách, ví dụ mã chính của đợt như `XANH50` phải đứng đầu). Ví dụ đợt `["XANH50", "GIAM20", "SANBAY"]` phải giữ nguyên thứ tự đó, nhưng sắp xếp theo bảng chữ cái lại cho `["GIAM20", "SANBAY", "XANH50"]` — sai. Ngoài ra set không lưu thứ tự chèn nên không thể "khôi phục" thứ tự ban đầu từ set; sắp xếp còn tốn O(k log k) thay vì O(n) trung bình của set "đã gặp" + list kết quả. Vì vậy phải duyệt list đầu vào theo đúng thứ tự, dùng set để kiểm tra trùng và list để ghi kết quả.

## 7. Bộ nhớ phụ

- `clean_codes` sau khi sửa: `seen` chứa tối đa `n` mã đã chuẩn hóa (O(n)), `result` chứa tối đa `n` mã (O(n)). Tổng bộ nhớ phụ (không tính list đầu vào) là **O(n)** — chính xác hơn O(k) cho `result` (k ≤ n là số mã không trùng) và O(k) cho `seen`; trường hợp xấu nhất k = n nên O(n).
- `new_codes` sau khi sửa: `old` là set có tối đa `m` mã (O(m)); `clean_codes(incoming)` tạo `seen` + list kết quả tạm mỗi thứ tối đa O(n); list kết quả trả về tối đa O(n). Tổng **O(m + n)** bộ nhớ phụ. (Khi tạo `old`, list trung gian do `clean_codes(existing)` trả về cũng chỉ O(m) và được giải phóng ngay sau khi chuyển thành set.)
- So với mã cũ: `new_codes` cũ cũng O(m + n) bộ nhớ (vì `old` là list O(m)), nhưng đổi thời gian O(n·m) lấy O(m + n); bộ nhớ không tăng về bậc Big-O.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Đợt rỗng: `clean_codes([])` | `[]` | `[]` |
| Chỉ có mã rỗng và khoảng trắng: `clean_codes(["", "   ", "\t", "  "])` | `[]` | `[]` |
| Cùng một mã viết ba kiểu: `clean_codes(["GIAM20", "giam20 ", " Giam20"])` | `["GIAM20"]` | `["GIAM20"]` |
| Mã mới trùng với mã cũ khác hoa thường: `new_codes(["XANH50", "SanBay"], [" xanh50", "SANBAY ", "DEMMUA", "demmua"])` | `["DEMMUA"]` (chỉ còn mã thật sự mới, đúng thứ tự, đã in hoa và bỏ trùng) | `["DEMMUA"]` |
| Đợt không có mã mới: `new_codes(["XANH50", "GIAM20"], ["giam20", "XANH50 ", " giam20 "])` | `[]` | `[]` |
