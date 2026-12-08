# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | ko cần nhập dữ liệu  | in từng đơn theo số thứ tự mã đơn , người nhận, quận , tiền thu hộ | danh sách rỗng ko có đơn hiển thị tổng số đơn là 0 thì hiện 0đ  |
| 2 | Mã đơn (str), người nhận (str),quận(str),tiền thu hộ(int)|mã đơn thành chư sin hoa và bỏ khoảng trắng 2 đầu.Thêm đơn vào cuối danh sách in ra đã thêm đơn cùng mã và hiện có n đơn | Mã đơn trống: Mã đơn không được để trống , mã trùng: Mã đơn đã tồn tại,người nhận trống:Tên người nhận không được để trống,quận trống: Tên quận không được để trống,Tiền thu hộ âm: tiền thu hộ phải là số nguyên k âm |
| 3 | mã đơn(str)|bỏ khoảng trắng 2 đầu và chuyển thành in hoa.Tìm từ đầu danh sách tìm thấy thì xem thông tin đơn và số lần so sách  |nếu không tìm thấy in không tìm thấy đơn cùng mã  |
| 4 |tên quận(str)|đếm số đơn có tên quận trùng , ko phân biệt chữ hoa chữ thường tên có trong đơn nào|nếu k có đơn thuộc quận , kết quả là 0 đơn  |
| Menu |lựa chọn từ 1-5 (str) |thực hiện chức năng tương ứng |nếu nhập abc hoặc 7 thì thông báo phải chọn từ 1-5 và cho nhập lại   |

## 2. Luồng chương trình
Khởi tạo danh sách đơn hàng bằng hàm make_orders().
Hiển thị menu gồm 5 chức năng.
Nhận lựa chọn của người dùng từ bàn phím.
Kiểm tra lựa chọn:
Chọn 1: Gọi show_orders() để hiển thị danh sách đơn và tổng tiền thu hộ.
Chọn 2: Gọi add_menu() để nhập thông tin, kiểm tra dữ liệu và thêm đơn mới nếu hợp lệ.
Chọn 3: Gọi find_menu() để tìm đơn theo mã và đếm số lần so sánh.
Chọn 4: Gọi district_menu() để đếm số đơn theo quận.
Chọn 5: In thông báo Đã lưu ca làm việc. Tạm biệt! và kết thúc chương trình.
Trường hợp khác: In thông báo lựa chọn không hợp lệ và yêu cầu nhập lại.
Sau khi thực hiện chức năng 1, 2, 3 hoặc 4, quay lại menu chính.
Tiếp tục lặp cho đến khi người dùng chọn chức năng 5.

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 lần| 1 lần |
| Mã ở cuối | 5 lần| n lần |
| Mã không có | 5 lần |n lần |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
|1 xem danh sách và tổng tiền  | o(n) | phải duyệt qua toàn bộ n đơn hàng để in thông tin và tính tổng tiền thu hộ  |
|2 Thêm đơn mới | o(n) |Cần kiểm tra mã đơn có bị trùng hay không   |
| 3 Tra cứ đơn theo mã  | o(n)  |  Sử dụng tìm kiếm tuyến tính trường hợp tốt nhất O(1), trường hợp xấu nhất O(n). |
| 4 Đếm số đơn theo quận  | o(n)  | Phải duyệt toàn bộ danh sách để đếm tất cả đơn thuộc quận được nhập |
