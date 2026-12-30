# Máy chủ cảnh báo Jungle Stock

Dịch vụ cho một chủ tài khoản, chạy trên Linux với Python 3.12 và aiohttp 3.14. Dữ liệu được lưu cục bộ trong thư mục trạng thái của tài khoản chạy dịch vụ.

1. Tạo bot riêng, nhắn cho bot để mở hội thoại. Cấu hình các biến môi trường riêng cho dịch vụ. `TELEGRAM_BOT_TOKEN` là token của bot, `ALLOWED_USER_IDS` phải là đúng một ID cuộc trò chuyện riêng dạng số dương, `JUNGLE_OWNER` là tên đăng nhập Tailscale của chủ máy. Giữ các giá trị này ngoài kho Git.
2. Cài aiohttp. Chạy `python3 -B test_service.py` để kiểm tra với Telegram giả lập. Chạy `python3 -B service.py` dưới trình quản lý dịch vụ có tự khởi động lại.
3. Dùng `tailscale serve --bg --https=8448 http://127.0.0.1:8792`. Chỉ dùng sau Tailscale Serve trên máy dành riêng cho chủ tài khoản. Ứng dụng tin cậy tiêu đề danh tính do proxy cục bộ cung cấp. Không mở cổng backend ra LAN hoặc Internet.
4. Mở địa chỉ HTTPS từ Serve, kiểm tra đích nhận bằng nút gửi thử, rồi làm theo [hướng dẫn ghép Zepp](../).

Dịch vụ chỉ lưu mã, ngưỡng, trạng thái báo và thời điểm cập nhật. VPS cung cấp giá khớp, SSI được dùng để đối chiếu ngày giao dịch. Telegram nhận mã, giá, ngưỡng và thời điểm khi có cảnh báo. Không có thông tin cấu hình cá nhân trong thư mục này.
