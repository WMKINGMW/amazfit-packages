# Jungle Stock 2.4.0 Beta · Balance 3

[Hướng dẫn sử dụng](../) · [Ứng dụng](../../) · [Bản 2.3.1](../beta-2.3.1/)

![Menu VNStock, ba ô biểu đồ mini và kiểu giá thông thường](preview.png)

| Quét bằng Zepp | Jungle Stock 2.4.0 |
| :---: | --- |
| <img src="amazfit-balance-3.png" width="224" alt="QR Jungle Stock 2.4.0"> | [Mở QR](amazfit-balance-3.png) · [Tải ZIP](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/apps/jungle-stock/beta-2.4.0/amazfit-balance-3.zip)<br>Zepp OS API 4.0 · Gói thử đến 06 giờ 49 ngày 02/01/2027 theo giờ Việt Nam. |

Cài đè lên 2.3.1 để giữ danh mục và thiết lập. Mã ứng dụng 1099973.

## Biểu đồ mini

Giữ một ô rồi chọn **VNStock → Biểu đồ mini · 60 phút → mã**. Lựa chọn **Mã · Giá · %** vẫn hoạt động độc lập. Chạm ô để xem chi tiết.

- 12 khoảng, mỗi khoảng 5 phút. Đường ngang là giá tham chiếu. Cột mới nhất ở bên phải cập nhật theo giá khớp. Lịch sử lấy từ VNDirect, giá hiện tại từ VPS.
- Xanh lá trên tham chiếu, đỏ dưới tham chiếu, vàng bằng tham chiếu. Tím là trần, xanh dương là sàn.
- Khoảng thiếu dữ liệu để trống. Nếu dùng nến phiên trước khi chưa có giá mới, ô có dấu * và ngày. Nếu không tải được lịch sử, ô vẫn có thể hiện giá và biến động.
- Khi màn hình tắt, đồng hồ dừng tải giá và biểu đồ.

## Cảnh báo Telegram riêng

Tính năng tùy chọn, cần máy chủ cá nhân và bot Telegram đã cấu hình. [Mã nguồn và cách tự triển khai máy chủ](monitor/).

1. Mở trang quản lý khi đã kết nối Tailscale. Bấm **Gửi thử Telegram**. Cho phép thông báo Telegram trên điện thoại và trong mục thông báo ứng dụng của Zepp cho Balance 3.
2. Chọn một cách đặt ngưỡng. Có thể thêm ngay trên trang quản lý. Hoặc vào **Zepp → Jungle Stock → Máy chủ**, dán địa chỉ sao chép từ trang quản lý, chọn **Bật đồng bộ**.
3. Trong Zepp, chọn **••• → Cảnh báo**, nhập ngưỡng theo đồng/CP. Kiểm tra trạng thái **Đã đồng bộ** sau mỗi thay đổi. Nếu còn chờ, mở Jungle Stock trên đồng hồ rồi bấm **Đồng bộ lại** khi đang kết nối Tailscale.
4. Chỉ mã và hai ngưỡng được gửi từ Zepp đến máy chủ. Mã đã đồng bộ sẽ dùng Telegram thay cho cảnh báo cục bộ. Ngưỡng nhập trực tiếp trên web được quản lý riêng. Nếu trùng mã, Zepp được ưu tiên.

Máy chủ kiểm tra theo chu kỳ 5 giây từ thứ Hai đến thứ Sáu, 09:00–11:30 và 13:00–15:00 theo giờ Việt Nam. Chỉ gửi cảnh báo khi giá khớp đạt hoặc vượt một ngưỡng (≥ hoặc ≤), sau khi xác nhận ngày giao dịch. Mẫu đầu tiên đã đạt ngưỡng cũng được tính. Giá ở nguyên ngoài ngưỡng không gây báo lặp trong ngày. Có khoảng nghỉ 5 phút giữa hai cảnh báo cùng chiều.

Máy chủ tiếp tục chạy khi thoát app. Muốn ngừng, xóa ngưỡng ở nơi đã tạo hoặc tắt đồng bộ trong Zepp và kiểm tra máy chủ đã nhận thay đổi. Gỡ app không tự xóa ngưỡng trên máy chủ. Nếu ngắt mạng, ngưỡng cũ có thể vẫn còn hiệu lực. Việc rung phụ thuộc kết nối và cài đặt thông báo. Có thể bỏ lỡ biến động ngắn giữa hai lần lấy mẫu hoặc khi nguồn dữ liệu gián đoạn.

[Ảnh mô phỏng cài đặt Zepp](settings.png). Hình minh họa dùng số liệu giả lập. Đã kiểm thử bằng mô phỏng và kiểm tra nguồn nến thật, chưa thử trên Balance 3 thật.
