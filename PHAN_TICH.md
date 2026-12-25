# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Thông báo lỗi / Bẫy |
|---|---|---|---|
| Tạo đơn | Số điện thoại (str), danh sách thuốc (str) | Mã đơn DTxxxx | Sai SĐT; sai định dạng thuốc; thuốc lặp; đơn lỗi không tăng mã |
| Tra cứu đơn | Số điện thoại (str), lựa chọn (int) | Danh sách mã đơn hoặc thuốc mua nhiều nhất | Khách chưa có đơn |
| Hủy đơn | Mã đơn (str) | Số điện thoại của khách | Không có đơn cần hủy |
| Thoát | Lựa chọn 4 | Thông báo số đơn đang lưu và kết thúc | Lựa chọn ngoài 1-4: báo không hợp lệ |

## 2. Luồng chương trình

1. Khởi tạo sổ đơn thuốc gồm hai dict `orders`, `by_phone` và biến `next`.
2. Hiển thị menu chính, nhận lựa chọn từ người dùng.
3. Nếu chọn tạo đơn:
   - Kiểm tra số điện thoại.
   - Phân tích và kiểm tra danh sách thuốc, phát hiện thuốc trùng bằng `set`.
   - Tạo mã đơn, lưu vào hai dict và tăng `next`.
4. Nếu chọn tra cứu:
   - Tìm danh sách mã đơn theo số điện thoại.
   - Cho phép xem danh sách đơn hoặc thuốc mua nhiều nhất.
5. Nếu chọn hủy đơn:
   - Kiểm tra mã đơn, xóa khỏi `orders` và `by_phone`.
6. Nếu chọn thoát: in số đơn đang lưu và kết thúc chương trình.
7. Nếu dữ liệu sai: thông báo lỗi và quay lại menu chính.

## 3. Hai dict sau từng thao tác

Giả sử sổ mẫu có:
- DT0001: khách 0912345678.
- DT0002: khách 0987654321.
- DT0003: khách 0912345678.

| Thao tác | orders (mã đơn → số điện thoại) | by_phone (số điện thoại → danh sách mã đơn) |
|---|---|---|
| Khởi tạo | DT0001→0912345678; DT0002→0987654321; DT0003→0912345678 | 0912345678→[DT0001, DT0003]; 0987654321→[DT0002] |
| Tra cứu khách 0912345678 | Không đổi | Không đổi |
| Tạo đơn lỗi (thuốc lặp) | Không đổi | Không đổi |
| Tạo đơn lỗi (sai định dạng) | Không đổi | Không đổi |
| Tạo đơn DT0004 cho khách 0987654321 | Thêm DT0004→0987654321 | 0987654321→[DT0002, DT0004] |
| Hủy DT0001 | Xóa DT0001 | 0912345678→[DT0003] |
| Hủy DT0009 không tồn tại | Không đổi | Không đổi |

*Lưu ý: Tra cứu không làm thay đổi dữ liệu; hủy hết đơn thì khách không còn trong danh sách đơn hợp lệ.*

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

- **Thời điểm tạo mã:** Chỉ tạo mã và tăng `next` sau khi kiểm tra số điện thoại và toàn bộ danh sách thuốc thành công. Nhờ đó, đơn lỗi không làm nhảy mã.
- **Tra cứu bằng list:** Phải duyệt toàn bộ N đơn, độ phức tạp O(N).
- **Tra cứu bằng dict `by_phone`:** Tìm khách có độ phức tạp O(1) trung bình; lấy danh sách K đơn của khách có độ phức tạp O(K).
- **Kết luận:** Dùng dict giúp tra cứu nhanh hơn vì không cần duyệt toàn bộ đơn thuốc của nhà thuốc.