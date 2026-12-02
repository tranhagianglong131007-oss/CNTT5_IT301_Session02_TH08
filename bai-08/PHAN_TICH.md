# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1 |sub_choice (str), k (str khi chọn 2) |in ra danh sách Voucher , in k voucher gần nhất | rỗng hoặc sai menu |
2  | mã voucher (str), giá trị (str) | thêm thành công vào danh sách| Mã sai hoặc giá trị sai|
3  | sub_choice (str: "1"/"2")| In Mã trùng: ( lần), ... theo mã tăng dần.| ds rỗng , chọn sai menu
4  | Bảng đo timeit (ms) và tỉ lệ tăng với n = 1000, 2000, 4000.| 


## 2. Luồng chương trình
Khởi tạo: Gọi make_vouchers() tạo bản sao 7 voucher mẫu (vouchers).

Vòng lặp menu chính (while True):

Hiển thị menu và đọc choice.

"1" (Xem lô voucher): Nếu vouchers rỗng thì in Lô voucher đang trống.; ngược lại đọc sub_choice: chọn 1 in toàn bộ kèm dòng Tổng:  voucher, giá trị k; chọn 2 đọc k (kiểm tra nguyên dương) và in k voucher mới nhất trước; sai sub_choice in Lựa chọn không hợp lệ..
"2" (Phát thêm voucher): Đọc mã và giá trị, gọi hàm phát thêm (mã trùng vẫn thêm); thành công thì in Đã phát  trị giá k. Lô có  voucher.; gặp ValueError thì in Lỗi: thông báo. và giữ nguyên lô.
"3" (Kiểm tra mã trùng): Đọc sub_choice (1 chọn find_duplicates_v1, 2 chọn find_duplicates_v2); không có trùng thì in Không có mã trùng., có trùng thì in Mã trùng:  ( lần), ... theo mã tăng dần; sai sub_choice in Lựa chọn không hợp lệ..
"4" (Đo so sánh): Gọi benchmark() đo bằng timeit trên make_big_vouchers với n = 1000, 2000, 4000 rồi in bảng kết quả.
"5" (Thoát): In Đã khóa lô voucher. Tạm biệt! và dừng vòng lặp.

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1
Duyệt từng phần tử i từ 0 đến n - 1. Kiểm tra ngược từ 0 đến i - 1 xem mã tại i đã từng xuất hiện chưa; nếu chưa thì duyệt tiếp từ i + 1 đến n - 1 để đếm tổng số lần xuất hiện. Nếu số lần >= 2 thì thêm [mã, số_lần] vào danh sách kết quả, cuối cùng sắp xếp danh sách kết quả theo mã tăng dần.
### Giải pháp 2
rích ra danh sách mới chỉ chứa các mã voucher rồi sắp xếp tăng dần bằng sorted() (không làm đổi lô gốc). Sau khi sắp xếp, các mã giống nhau nằm liền kề nhau nên chỉ cần duyệt một lượt duy nhất để gom nhóm và đếm các đoạn liên tiếp có độ dài >= 2.
## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | | |
| Bộ nhớ phụ | | |
| Độ dễ đọc | | |
| Dễ bảo trì | | |
| Phù hợp lô 200.000 mã | | |

Phiên bản Python, máy đo:

n | giải pháp 1 (ms) | giải pháp 2 (ms)
1000 | 34.0 | 0.1
2000 | 109.7 (x3.2) | 0.2 (x1.3)
4000 | 444.5 (x4.1) | 0.4 (x1.8)
Lựa chọn và lý do:
