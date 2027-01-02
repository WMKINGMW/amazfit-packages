# Jungle Stock 2.4.8 Beta · Balance 3

[Hướng dẫn](../) · [Bản 2.4.7](../beta-2.4.7/)

## Tối ưu pin & khắc phục hao pin nền trong 2.4.8 Beta

- **Triệt tiêu đánh thức CPU mỗi 10 giây khi tắt màn hình (`keep-awake.js`):** Trước đây vòng lặp `renew()` vẫn chạy `setTimeout(..., 10000)` vô tận ngay cả khi màn hình đã tắt (`dark = true`), làm đánh thức CPU ~8.640 lần/ngày và ngăn Balance 3 vào deep sleep. Bản 2.4.8 dừng hoàn toàn timer ngay khi màn hình tắt và chỉ thức dậy tức thì qua sự kiện `Screen.onChange` / `onResume` khi bạn lắc tay hoặc bấm nút.
- **Chế độ Tắt sau 15 giây không còn poll nền 10s:** Ở chế độ 15 giây, app chỉ đặt `setPageBrightTime(15000)` lúc sáng màn và không giữ vòng lặp kiểm tra 10 giây liên tục. Chế độ **Luôn sáng** vẫn gia hạn bình thường mỗi 5 phút khi màn hình đang sáng và dừng ngay khi màn hình tắt.
- **Chống lọt vòng lặp 1 giây khi tắt màn (`face.js`):** Bổ sung cơ chế tự ngắt an toàn nếu firmware bỏ lỡ sự kiện tắt màn hình, đảm bảo vòng lặp 1s, hoạt ảnh rừng gió, cảm biến nhịp tim/la bàn và luồng kéo giá đều dừng sạch trong vòng 1 giây.
- **Ước tính `Days` chính xác hơn cho đồng hồ pin khỏe (`endurance.js`):** Mở rộng cửa sổ lưu lịch sử xả pin từ **6 giờ lên 24 giờ** để bao gồm cả thời gian ngủ qua đêm lẫn dùng ban ngày, tránh báo thấp giả (~5 Days) chỉ vì vài tiếng dùng cao điểm.
- **Giữ nguyên 100% tốc độ xem chứng khoán:** Nhịp cập nhật 1 giây/lần trong phiên giao dịch, mở thẳng app khi đánh thức (`setWakeUpRelaunch`) và cache giá gần nhất đều không thay đổi.

## Hướng dẫn cài đặt & tối ưu pin trên Balance 3

1. Mở ứng dụng **Zepp** trên điện thoại → **Thiết bị (Balance 3) → Chế độ nhà phát triển → + → Quét mã QR** bên dưới.
2. **Cập nhật đè trực tiếp** lên bản đang dùng (không cần gỡ bản cũ) để giữ nguyên 9 ô Data, danh mục cổ phiếu và cảnh báo.
3. Mở **Jungle Stock** trên đồng hồ, **nhấn giữ biểu tượng pin bên trái** để kiểm tra thiết lập tối ưu:
   - Màn hình: chọn **Tắt sau 15 giây**.
   - Nhịp tim: chọn **Tiết kiệm** nếu muốn pin lâu tối đa (chỉ đọc số đo hệ thống thay vì bật đèn đo liên tục mỗi lần lắc tay xem giờ).
   - Độ sáng: chọn **Độ sáng Tự động** hoặc chỉnh mức vừa phải bằng phím cứng lên/xuống.
4. **Kiểm tra lại sau 12–24 giờ:** Chạm vào biểu tượng pin để xem mục **Hao X.XX% mỗi giờ** và biểu đồ 24 giờ (số `Days` sẽ ổn định và chính xác dần sau một chu kỳ ngày/đêm).

Toàn bộ 27 bộ kiểm thử tự động (bao gồm bài test hồi quy pin 2.4.8) đã đạt.

![QR Zepp](amazfit-balance-3.png)

[Gói cài](amazfit-balance-3.zip) · [Bản trước](../beta-2.4.7/)
