# Jungle Stock 2.2.0 Beta · Balance 3

[Hướng dẫn sử dụng](../) · [Ứng dụng](../../) · [Bản trước](../beta-2.1.0/)

![Mô phỏng số ngày còn lại dưới pin, điều khiển nhịp tim và ô Pulse](preview.png)

| Quét bằng Zepp | Bản 2.2.0 |
| :---: | --- |
| <img src="amazfit-balance-3.png" width="224" alt="QR Jungle Stock 2.2.0 Beta"> | [Mở QR](amazfit-balance-3.png) · [Tải ZIP](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/apps/jungle-stock/beta-2.2.0/amazfit-balance-3.zip)<br>Zepp OS API 4.0 · Gói thử 48 giờ, đến 00 giờ 27 ngày 02/01/2027 theo giờ Việt Nam. |

Cập nhật trực tiếp từ bản 2.1.0 để giữ danh mục, bố cục và độ sáng. Mã ứng dụng 1099973.

## Giữ biểu tượng pin để chọn cách đo tim

- **Liên tục** dùng chung một lần đăng ký cảm biến cho các ô tim đang mở. BPM và điểm cuối Pulse 60M cập nhật theo từng kết quả cảm biến. Đồ thị vẫn có trục thời gian theo phút. Tần suất đo phụ thuộc đồng hồ.
- **Tiết kiệm** dùng số đo định kỳ của hệ thống. Số BPM màu nhạt là kết quả gần nhất của hệ thống.
- Ứng dụng dừng đo liên tục khi tắt màn hình, mở menu, rời mặt hoặc bỏ hết ô BPM và biểu đồ tim. Dùng đồng thời Luôn sáng và Liên tục có thể làm pin hao nhanh hơn.

## Số ngày ước tính

Dưới phần trăm pin, `3 Days` hoặc `2.5 Days` là ước tính từ tốc độ hao pin gần đây. App tính cả khoảng thời gian màn hình tắt và lưu các mốc % pin ngay trên đồng hồ. Khi chưa ghi nhận đủ 2 điểm phần trăm và 10 phút, dòng này hiện `-- Days`. App bắt đầu đo lại khi phát hiện mức pin tăng.

Ảnh dùng số liệu minh họa. Đã kiểm thử bằng mô phỏng. Thời gian nhận số đo và mức hao pin thực tế cần được kiểm tra trên Balance 3.
