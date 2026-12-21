# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- Họ tên: Nguyễn Vũ Thành
- Lớp: CNTT4
- Link repository: (dán link github)
- Máy đo (CPU, hệ điều hành) và phiên bản Python: windows, python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng                                | Cấu trúc đã chọn           | Thao tác chính và Big-O     | Lý do chọn                                           | Phương án đã loại và vì sao             |
| ---------------------------------------- | -------------------------- | --------------------------- | ---------------------------------------------------- | --------------------------------------- |
| Hàng xe chờ (FR-01, FR-05)               | LinkedQueue (2 hàng riêng) | enqueue O(1), dequeue O(1)  | xếp hàng vào trước ra trước, thêm xóa đầu cuối nhanh | list vì pop(0) dời mảng mất O(n)        |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | 2 LinkedQueue + biến đếm   | check đếm + dequeue O(1)    | code gọn, đủ 3 ưu tiên thì gọi 1 thường r reset      | 1 deque chung vì chèn giữa mệt với O(n) |
| Xe rời hàng chờ (FR-07)                  | LinkedQueue.roi_hang       | duyệt nối tắt O(n)          | đứng ở current ngó next nối tắt là xong              | heap vì xóa giữa hàng phiền             |
| Lịch sạc có Hoàn tác, Làm lại (FR-03)    | list + 2 LinkedStack       | push/pop O(1), ds_lich O(n) | lifo đúng kiểu undo redo                             | copy nguyên list mỗi lần tốn ram        |
| Danh sách 5 xe vừa gọi (FR-06)           | deque(maxlen=5)            | append O(1)                 | tự đẩy xe cũ ra khỏi code tay                        | list phải tự check len r pop(0)         |
| Tính tiền theo bậc (FR-08)               | đệ quy trên bang_gia       | O(k) với k là số bậc        | đề bắt đệ quy ko cho dùng loop                       | for vì sai đề                           |

## 2. Độ phức tạp các phương thức

| Phương thức                     | Big-O (xấu nhất) | Lý do (một câu)                             |
| ------------------------------- | ---------------- | ------------------------------------------- |
| LinkedQueue.enqueue             | O(1)             | có sẵn tail nối phát ăn luôn                |
| LinkedQueue.dequeue             | O(1)             | cắt ở head k cần duyệt                      |
| LinkedQueue.roi_hang            | O(n)             | xui nhất đi hết n node                      |
| LichSac.huy_lich                | O(n)             | tìm xóa trong list tốn dịch mảng            |
| LichSac.hoan_tac (thao tác huỷ) | O(n)             | pop stack O(1) nhưng chèn lại vào list O(n) |
| TramSac.xe_den                  | O(n)             | phải duyệt 2 hàng check trùng biển số       |
| TramSac.goi_xe                  | O(1)             | check size + đếm r dequeue, append          |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 35.8 | 6.0 | 1.5
40000 | 159.3 | 22.8 | 5.0
80000 | 685.1 | 28.5 | 4.3
```

Nhận xét: n gấp đôi thì list.pop(0) tăng cỡ 4 lần vì nó O(n²). còn LinkedQueue vs deque chỉ tăng cỡ gấp đôi vì O(n). nên dùng deque hoặc LinkedQueue cho voltgo, deque nhanh hơn tí do viết bằng C.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm              | Đúng/Sai với yêu cầu | Big-O | Giải thích                                                                        |
| ---------------- | -------------------- | ----- | --------------------------------------------------------------------------------- |
| ai_tong_kwh      | đúng                 | O(n)  | cộng dồn bình thường, dùng đc                                                     |
| ai_bo_phien_xong | sai                  | O(n²) | vừa duyệt vừa remove làm hỏng list gốc với bỏ sót phần tử khi 2 cái xong sát nhau |
| ai_dem_luot      | đúng mà chậm         | O(n²) | gọi count vs tạo list trong loop, đổi sang dict cho về O(n)                       |
