# Phân tích và thiết kế: hợp nhất đơn Flash Sale Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem đơn của hai máy chủ | Không cần nhập | Danh sách đơn máy chủ A và B | Không có |
| 2. Chọn giải pháp hợp nhất | Số 1 hoặc 2 (chuỗi) | Đang dùng giải pháp 1 hoặc 2 | Lỗi: Giải pháp phải là 1 hoặc 2 |
| 3. Xem danh sách đơn hợp nhất | Không cần nhập | Danh sách đơn đã gộp, số đơn, số phép so sánh | Không có |
| 4. Phân bổ hàng | Số lượng hàng trong kho (chuỗi số) | Từng dòng mã đơn nhận số sản phẩm, tổng số đơn được giao | Lỗi: Số hàng phải là số nguyên từ 1 đến 100000 |
| 5. Đo so sánh hai giải pháp | Không cần nhập | Bảng n, thời gian (ms), số phép so sánh của 2 giải pháp | Không có |
| 6. Thoát | Số 6 (chuỗi) | Tạm biệt! | Ngoài 1-6 báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. |

## 2. Luồng chương trình

1. Khởi tạo dữ liệu mẫu hai máy chủ A và B, chọn mặc định giải pháp 2.
2. Lặp hiển thị menu và nhận lựa chọn từ người dùng bằng match case.
3. Thực hiện chức năng tương ứng; nếu có ValueError thì in Lỗi kèm thông báo và quay lại menu.
4. Chọn 6 để in Tạm biệt! và dừng vòng lặp.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

- Giải pháp 1 (O(n log n)): Nối danh sách A trước, B sau thành một danh sách mới, rồi dùng Merge sort tự viết sắp xếp lại theo thời điểm.
- Giải pháp 2 (O(n)): Vì hai danh sách A và B đã tăng dần sẵn theo thời điểm, dùng hai con trỏ i cho A và j cho B đi qua một lượt để gộp thẳng vào danh sách kết quả.

Hình minh họa giải pháp 2:

    A: [10:00:01, 10:00:03, ...]  <- i
    B: [10:00:02, 10:00:03, ...]  <- j
    So sánh A[i] <= B[j] -> lấy phần tử nhỏ hơn đưa vào kết quả rồi tăng con trỏ tương ứng.

Mã giả giải pháp 2:

    i = 0, j = 0, dem = 0
    khi i < len(A) va j < len(B):
        dem = dem + 1
        neu A[i][0] <= B[j][0]:
            them A[i] vao ket qua, i = i + 1
        nguoc lai:
            them B[j] vao ket qua, j = j + 1
    them phan con du cua A hoac B vao ket qua

## 4. Số phép so sánh; tính ổn định của giải pháp 1

- Với dữ liệu mẫu (mỗi máy chủ 4 đơn, tổng 8 đơn): giải pháp 1 chia đôi và trộn nhiều tầng nên tốn 15 phép so sánh; giải pháp 2 chỉ trộn trực tiếp một lần giữa A và B nên tốn 7 phép so sánh.
- Tính ổn định của giải pháp 1: khi nối A trước B rồi dùng Merge sort với điều kiện so sánh <= (lấy bên trái nếu bằng nhau), các đơn cùng thời điểm của máy chủ A luôn đứng trước máy chủ B.
- Khi nào vẫn cần giải pháp 1: khi dữ liệu đầu vào từ các máy chủ chưa được sắp xếp sẵn theo thời điểm.

## 5. So sánh 5 tiêu chí và số đo

Python 3.15.2, MSI GF65

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) | So sánh 1 | So sánh 2 |
|---|---|---|---|---|
| 2000 | 2.9 | 0.2 | 11795 | 1931 |
| 4000 | 6.7 | 0.5 | 25699 | 3971 |
| 8000 | 13.6 | 1.1 | 55451 | 7995 |

So sánh 5 tiêu chí:
- Thời gian: giải pháp 1 là O(n log n), giải pháp 2 là O(n) nên nhanh hơn rõ rệt khi n lớn.
- Bộ nhớ phụ: cả hai đều cần tạo danh sách kết quả mới O(n); giải pháp 1 tốn thêm bộ nhớ chia mảng khi đệ quy.
- Tính ổn định: cả hai đều giữ đơn máy chủ A trước B khi cùng thời điểm nhờ dùng <=.
- Số phép so sánh: giải pháp 2 chỉ khoảng n phép so sánh, ít hơn nhiều so với giải pháp 1.
- Điều kiện đầu vào: giải pháp 1 chạy được với dữ liệu bất kỳ; giải pháp 2 yêu cầu hai danh sách đã sắp tăng dần sẵn.

## 6. Lựa chọn

Chọn giải pháp 2 làm mặc định vì hai máy chủ đã lưu đơn tăng dần theo thời điểm, giúp giảm mạnh số phép so sánh và thời gian xử lý.
