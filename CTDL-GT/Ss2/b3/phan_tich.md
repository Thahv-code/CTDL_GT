# Phân tích lỗi

1. Các cặp (i, j) bị tính là trùng với 5 đơn mẫu (theo kết quả 7 cặp trên Console): (0,0), (1,1), (2,2), (3,3) là đơn so với chính nó; (0,2) và (2,0) là cùng một cặp bị đếm hai lần; (1,4) là cặp trùng thật. Chỉ có 2 cặp đúng: (0,2) và (1,4).

2. Với `range(n - 1)`, `j` không bao giờ nhận giá trị n - 1 (đơn cuối). Ví dụ: cặp DH3002 và DH3005 (binh.tran, SP02) có j = 4 là đơn cuối nên bị bỏ sót.

3. Vòng trong phải là `range(i + 1, n)`: bắt đầu từ i + 1 nên không so với chính nó, không so lại cặp đã so (j > i), và chạy đến n - 1 nên không bỏ sót đơn cuối.

4. Hai vòng lặp lồng nhau, mỗi vòng chạy theo n, nên số bước cỡ n x n, tức O(n^2), không phải O(n). n(n - 1)/2 = (n^2 - n)/2 chỉ nhỏ hơn n^2 một nửa; Big-O bỏ hệ số 1/2 và số hạng nhỏ nên vẫn là O(n^2).

5. n tăng 10 lần (100 lên 1.000) thì số lần so sánh tăng từ 4.950 lên 499.500, khoảng 100 lần. Khớp với phản ánh của nhóm hạ tầng.

6. Với n = 100.000: 100.000 x 99.999 / 2 = 4.999.950.000, khoảng 5 tỷ lần so sánh.