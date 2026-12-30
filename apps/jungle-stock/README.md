# Jungle Stock · Amazfit Balance 3

[Trang chính](../../) · [Ứng dụng](../) · [Mặt Live Jungle](../../watchfaces/10-live-jungle-face/)

Mở ứng dụng để xem giờ, nhịp tim và giá cổ phiếu trên cùng một màn hình. Chọn một trong **10 cảnh rừng động** và tùy chỉnh **9 ô dữ liệu**. Jungle Stock đã tích hợp VNStock và có thể cài song song với ứng dụng VNStock riêng.

![Mô phỏng mặt Jungle, menu chọn dữ liệu và chế độ màn hình](beta-2.0.0/preview.png)

## Cài đặt

**[2.0.0 Beta](beta-2.0.0/)** · [Mở QR](amazfit-balance-3.png) · [Tải ZIP](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/apps/jungle-stock/amazfit-balance-3.zip)

<img src="amazfit-balance-3.png" width="256" alt="Quét trong Zepp để cài Jungle Stock cho Balance 3">

Trong Zepp, chọn **Balance 3 → Chế độ nhà phát triển → + → Quét**. [Cách bật chế độ nhà phát triển](https://docs.zepp.com/docs/guides/tools/zepp-app/). Mở Jungle Stock từ danh sách ứng dụng trên đồng hồ. Danh mục và cấu hình của VNStock cũ được lưu riêng.

## Thao tác trên đồng hồ

| Thao tác | Kết quả |
| --- | --- |
| Giữ hoặc chạm đúp một ô | Chọn loại dữ liệu, sau đó chọn mã trong danh sách hoặc bấm **+ Nhập mã** |
| Chọn **Hai giá** hoặc **Hai %** | Ghép hai mã vào một ô |
| Chạm một ô có một mã | Xem chi tiết cổ phiếu |
| Chạm phần giây bên phải | Mở bảng giá VNStock với 20 giao diện |
| Chạm đúp dấu hai chấm | Đổi cảnh. Mỗi cảnh nhớ chín ô riêng sau lần đầu sao chép bố cục |
| Chạm Pulse 60M | Xem biểu đồ 12 giờ. Chạm lần nữa để đóng |
| Giữ biểu tượng pin bên trái | Chọn **Luôn sáng** hoặc **Tắt sau 15 giây** |
| Bấm phím lên hoặc xuống | Điều chỉnh và lưu độ sáng |

Để quản lý danh mục, ghim mã, nhập số lượng và giá vốn, mở cài đặt **Jungle Stock** trong Zepp. Mã nhập riêng trên mặt được lưu vào danh sách gần đây.

## Dữ liệu và pin

- Giá tính theo nghìn đồng. **TC** là giá tham chiếu. Dấu `*` báo chưa đồng bộ hoặc lần nhận gần nhất đã quá 5 giây. Giờ nhận là lúc đồng hồ nhận gói dữ liệu.
- Khi đang xem mặt có ô cổ phiếu, ứng dụng hỏi giá qua Zepp mỗi giây nếu kết nối cho phép. Ứng dụng gộp các mã trùng, chờ lượt trước kết thúc và giãn nhịp khi mất mạng.
- Mặc định màn hình tắt sau 15 giây. Khi màn hình tắt, ứng dụng dừng hoạt ảnh và ngừng yêu cầu giá mới. Zepp OS có thể đóng ứng dụng. Jungle Stock dùng [cơ chế mở lại khi đánh thức](https://docs.zepp.com/docs/reference/device-app-api/newAPI/display/setWakeUpRelaunch/) để trở về trang trước. Chế độ Luôn sáng tốn pin hơn.
- Cấp quyền đọc nhịp tim để xem Pulse. Một số dữ liệu như BioCharge, HRV và Readiness tùy thuộc firmware. Ảnh minh họa dùng dữ liệu mô phỏng.
