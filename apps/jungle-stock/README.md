# Jungle Stock · Amazfit Balance 3

[Trang chính](../../) · [Ứng dụng](../) · [Mặt Live Jungle](../../watchfaces/10-live-jungle-face/)

Mở ứng dụng để xem giờ, nhịp tim và giá cổ phiếu trên cùng một màn hình. Chọn một trong **10 cảnh rừng động** và tùy chỉnh **9 ô dữ liệu**. Jungle Stock đã tích hợp VNStock và có thể cài song song với ứng dụng VNStock riêng.

![Mô phỏng mặt Jungle, trang chọn dữ liệu và menu VNStock](beta-2.1.0/preview.png)

## Cài đặt

**[2.1.0 Beta](beta-2.1.0/)** · [Mở QR](amazfit-balance-3.png) · [Tải ZIP](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/apps/jungle-stock/amazfit-balance-3.zip)

<img src="amazfit-balance-3.png" width="256" alt="Quét trong Zepp để cài Jungle Stock cho Balance 3">

Nếu đang dùng 2.0.0, hãy cập nhật trực tiếp để giữ dữ liệu. Ô từng ghép hai mã sẽ giữ mã đầu tiên. [Xem lại bản 2.0.0](beta-2.0.0/).

Trong Zepp, chọn **Balance 3 → Chế độ nhà phát triển → + → Quét**. [Cách bật chế độ nhà phát triển](https://docs.zepp.com/docs/guides/tools/zepp-app/). Mở Jungle Stock từ danh sách ứng dụng trên đồng hồ. Danh mục và cấu hình của VNStock cũ được lưu riêng.

## Thao tác trên đồng hồ

| Thao tác | Kết quả |
| --- | --- |
| Giữ hoặc chạm đúp một ô | Chọn **VNStock** ở góc trên trái trang 1 hoặc chọn dữ liệu khác |
| Chọn **VNStock → Mã · Giá · %** | Chọn một mã từ danh sách hoặc bấm **+ Nhập mã**. Dòng cuối hiển thị % so với giá tham chiếu |
| Chọn **VNStock → Tổng danh mục** | Xem giá trị hiện tại, % lãi/lỗ và tiền lãi/lỗ của các cổ phiếu đang giữ |
| Chạm một ô có một mã | Xem chi tiết cổ phiếu |
| Chạm phần giây bên phải | Mở bảng giá VNStock với 20 giao diện |
| Chạm đúp dấu hai chấm | Đổi cảnh. Mỗi cảnh nhớ chín ô riêng sau lần đầu sao chép bố cục |
| Từ trang 1, bấm mũi tên trái | Chọn **Heart → Pulse 60M**. Chạm biểu đồ để xem 12 giờ |
| Giữ biểu tượng pin bên trái | Chọn **Luôn sáng** hoặc **Tắt sau 15 giây** |
| Bấm phím lên hoặc xuống | Điều chỉnh và lưu độ sáng |

## Mua và bán trong Zepp

Trong cài đặt **Jungle Stock**, mỗi dòng hiển thị mã, số cổ phiếu và giá vốn bình quân. Chọn **••• → Mua** hoặc **Bán**, nhập số lượng và giá bằng đồng trên mỗi cổ phiếu. Kiểm tra các số dự kiến trước khi bấm lưu. Đây là sổ cá nhân, ứng dụng không gửi lệnh tới công ty chứng khoán.

- **Mua** cộng số cổ phiếu và tiền mua để tính lại giá vốn bình quân.
- **Bán** trừ số cổ phiếu và phần vốn tương ứng. Zepp hiển thị lãi/lỗ đã chốt và mức hòa vốn sau bán cho lượng còn lại. Bán hết vẫn giữ mã theo dõi.
- **Sửa vốn** dùng để điều chỉnh số dư. Mức hòa vốn sau bán được tính lại từ lần sửa vốn hoặc lần mở vị thế mới nhất. Số liệu chưa tính phí và thuế.
- **Ô tổng** chỉ tính phần đang giữ, kể cả các mã chưa đưa lên mặt đồng hồ. Lãi/lỗ đã chốt hiển thị riêng trong Zepp.

[Ảnh mô phỏng danh sách và màn hình bán](beta-2.1.0/settings.png)

## Dữ liệu và pin

- Giá cổ phiếu tính theo nghìn đồng. **M** là triệu đồng trong ô tổng. Xanh là lãi, đỏ là lỗ. Dấu `~` báo tổng có dùng giá tham chiếu. Khi thiếu giá, ứng dụng tránh cộng một phần danh mục.
- **TC** là giá tham chiếu. Dấu `*` báo chưa đồng bộ hoặc lần nhận gần nhất đã quá 5 giây. Giờ nhận là lúc đồng hồ nhận gói dữ liệu.
- Khi đang xem mặt có ô cổ phiếu, ứng dụng hỏi giá qua Zepp mỗi giây nếu kết nối cho phép. Ứng dụng gộp các mã trùng, chờ lượt trước kết thúc và giãn nhịp khi mất mạng.
- Mặc định màn hình tắt sau 15 giây. Khi màn hình tắt, ứng dụng dừng hoạt ảnh và ngừng yêu cầu giá mới. Zepp OS có thể đóng ứng dụng. Jungle Stock dùng [cơ chế mở lại khi đánh thức](https://docs.zepp.com/docs/reference/device-app-api/newAPI/display/setWakeUpRelaunch/) để trở về trang trước. Chế độ Luôn sáng tốn pin hơn.
- Cấp quyền đọc nhịp tim để xem Pulse. Một số dữ liệu như BioCharge, HRV và Readiness tùy thuộc firmware. Ảnh minh họa dùng dữ liệu mô phỏng.
