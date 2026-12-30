# VNStock 1.9.2 Beta · Amazfit Balance 3

**Bảng giá vẫn yêu cầu cập nhật mỗi giây khi kết nối bình thường.** Bản này giảm tải khi mở lâu, giữ bố cục hai cột của mẫu 18 và các nhãn đánh giá trên 20 giao diện.

[Mở mã QR 1.9.2](amazfit-balance-3.png) · [Tải ZIP](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/apps/vnstock-watch/beta-1.9.2/amazfit-balance-3.zip) · [Hướng dẫn VNStock](../)

## Nhớ độ sáng

Bấm nút bên trái để chọn 1%, 5%, 10%, 20%, 40%, 60%, 80% hoặc 100%. Mức đã chọn được lưu cục bộ. Nếu chọn 1%, VNStock dùng lại 1% khi mở lần sau, kể cả khi chuyển giao diện. Khi đang mở, ứng dụng kiểm tra độ sáng mỗi 10 giây và áp dụng lại lựa chọn nếu hệ thống báo mức khác. Khi thoát, đồng hồ trở về độ sáng và chế độ tự động trước khi vào ứng dụng.

## Khi để bảng giá mở lâu

- Khi số chữ số của tổng tài sản hoặc giá thay đổi, ứng dụng cập nhật riêng phần số. Các dòng bảng giá được giữ nguyên.
- Trên firmware có hỗ trợ thông báo cuộn, danh sách tái sử dụng tối đa 12 dòng để hiển thị lần lượt 50 mã. Nếu không nhận được xác nhận hỗ trợ, ứng dụng dùng cách hiển thị đầy đủ.
- Khi giá đứng yên, ứng dụng chỉ cập nhật thời gian và số thứ tự gói tin, không dựng lại bảng dữ liệu. Vẫn yêu cầu cập nhật mỗi giây khi đang xem giá và kết nối hoạt động bình thường.
- Khi giá đứng yên, giảm tần suất ghi bảng giá cục bộ và tệp VN Pulse. Khi có thay đổi, ứng dụng vẫn cập nhật màn hình ngay khi nhận dữ liệu. Các lần ghi định kỳ được tách khỏi thời điểm gia hạn giữ sáng. Khi tạm dừng hoặc thoát bình thường, ứng dụng lưu dữ liệu mới nhất.

## Kiểm tra với mẫu 18 Buồng lái

Bài thử dùng dữ liệu giả lập, 6 mã ở độ sáng 1%, không chạm hoặc cuộn trong 45 phút. Trong 30 phút đầu, số lần ghi bảng giá và VN Pulse giảm từ 182 ở bản 1.9.0 xuống 38 ở bản 1.9.2. Đây là số lần gọi ghi của hai tác vụ trong phép thử, không phải số lần ghi thực tế của bộ nhớ flash. Không tái hiện được lỗi khởi động lại đồng hồ trong môi trường mô phỏng.

## Cách kiểm tra khi gặp sự cố

Mở **Giao diện** và cuộn xuống dưới dòng phiên bản. Nếu Zepp OS cung cấp số liệu, tại đây có dung lượng RAM của VNStock và mức đỉnh, tính theo KiB. Mẫu đầu thường được lấy sau khoảng 10 giây, sau đó khoảng 5 phút một lần. Ứng dụng chỉ ghi đè một mẫu gần nhất trên đồng hồ, gồm số phút, RAM và đỉnh. Số liệu này không chứa mã cổ phiếu hoặc tài sản và không được gửi ra ngoài.

Nếu lặp lại, ghi nhận thời gian chờ, màn hình đang xem, có xuất hiện logo Amazfit hay chỉ tải lại VNStock. Sau khi mở lại, xem dòng **Phiên trước** nếu có. Mẫu cuối không nhất thiết trùng thời điểm sự cố và không tự xác định được nguyên nhân.

Đã thử với dữ liệu mô phỏng trong Node.js, gồm 24 giờ bảng giá đứng yên, 30 phút thay đổi liên tục và một giờ trang chi tiết. Chưa xác nhận trên phần cứng thật. Gói thử nghiệm có thời hạn 48 giờ kể từ lúc đóng gói.

## Cài bản 1.9.2 Beta

<p align="center">
  <img src="amazfit-balance-3.png" width="260" alt="Mã QR cài riêng VNStock 1.9.2 Beta cho Amazfit Balance 3">
</p>

1. Mở [mã QR riêng của bản 1.9.2](amazfit-balance-3.png) trên màn hình khác và kiểm tra kết nối giữa Zepp với Balance 3.
2. Nếu chưa bật chế độ nhà phát triển, vào **Zepp → Hồ sơ → Cài đặt → Giới thiệu** và chạm liên tiếp 7 lần vào biểu tượng Zepp.
3. Vào **Hồ sơ → Amazfit Balance 3 → Chế độ nhà phát triển → + → Quét**. Quét mã ở trên rồi xác nhận cài đặt. Nếu đang dùng VNStock, hãy cập nhật trực tiếp để hạn chế mất dữ liệu.
4. Mở VNStock trên đồng hồ, vào **Giao diện**, cuộn xuống cuối danh sách và kiểm tra dòng **VNStock 1.9.2**.

Gói thử nghiệm ghi thời hạn **48 giờ kể từ lúc đóng gói**, đến **15:37 ngày 01/01/2027** (giờ Việt Nam). Mã QR ở trang này luôn trỏ đến bản 1.9.2. Để lấy bản mới nhất, dùng [mã QR chung của VNStock](../amazfit-balance-3.png).
