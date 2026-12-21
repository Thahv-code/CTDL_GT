# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | gemini | (dán link chat vô đây) | hỏi code tram_sac, main, tien_sac, do_hieu_nang vs review ai_thong_ke |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | giữ | [{"kwh": 10}, {"kwh": 25}] ra 35, [] ra 0 | cộng dồn bth, chạy O(n) k có lỗi j hết |
| ai_bo_phien_xong | sửa | [{"bien_so": "A", "trang_thai": "xong"}, {"bien_so": "B", "trang_thai": "xong"}, {"bien_so": "C", "trang_thai": "dang_sac"}] | ai vừa duyệt for vừa remove nên hỏng luôn list gốc vs bỏ sót thằng B, đã viết lại bo_phien_xong bằng list mới O(n) |
| ai_dem_luot | sửa (tối ưu) | ["51K-123.45", "30A-111.11", "51K-123.45"] ra [("51K-123.45", 2), ("30A-111.11", 1)] | kết quả đúng nma chạy O(n^2) tại cứ tạo list check trùng vs gọi count trong loop, đổi sang dict cho nhanh |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

lúc hỏi hàm goi_xe vs so_xe_cho trong tram_sac.py thì ai tự bịa dùng len(self.hang_uu_tien) với len(self.hang_thuong) như kiểu list bth. xong lúc  chạy python -m pytest -q test_cong_khai.py (test_tram_xep_hang_va_goi_xe vs test_chuong_trinh_menu) nó báo lỗi TypeError: object of type 'LinkedQueue' has no len(), kéo theo chức năng 4 bên main cũng liệm k in đc "Ưu tiên (1): 51K-123.45". ktra lại ctdl.py thì class LinkedQueue chỉ có hàm .size() chứ k có __len__. sửa bằng cách đổi hết len(...) thành .size() trong tram_sac.py r chạy lại pytest thì pass 