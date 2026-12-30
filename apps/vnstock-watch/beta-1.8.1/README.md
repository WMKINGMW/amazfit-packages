# VNStock 1.8.1 Beta · Amazfit Balance 3

Bản này sửa lỗi **xoay núm để cuộn danh sách lại làm thay đổi độ sáng**. VNStock chỉ xử lý chỉnh sáng khi nhận đủ thao tác nhấn và thả của cùng một nút bên trái. Zepp OS tiếp tục xử lý thao tác cuộn trang.

[Quét mã cài bản 1.8.1](#cài-bản-181-beta) · [Tải ZIP 1.8.1](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/apps/vnstock-watch/beta-1.8.1/amazfit-balance-3.zip) · [Hướng dẫn danh mục và bản mới nhất](../)

<p align="center">
  <img src="../docs/carbon-cam.png" width="680" alt="Bảng giá VNStock và trang chi tiết FPT với số liệu minh họa trên giao diện Carbon cam">
</p>

## Cuộn danh sách và chỉnh độ sáng

| Thao tác | Kết quả mong đợi |
| --- | --- |
| Xoay núm theo hai chiều hoặc vuốt màn hình | Cuộn bảng giá, chi tiết mã và danh sách giao diện. |
| Bấm ngắn nút trên bên trái (UP) | Tăng một mức sáng. |
| Bấm ngắn nút dưới bên trái (DOWN) | Giảm một mức sáng. |
| Thoát về mặt đồng hồ | Khôi phục độ sáng và chế độ tự động của đồng hồ. |
| Mở lại VNStock | Dùng mức sáng đã lưu cho ứng dụng. |

Tám mức sáng vẫn là **1%, 5%, 10%, 20%, 40%, 60%, 80% và 100%**. Nếu lần xoay núm trước đã làm đổi mức được lưu ở bản 1.8.0, bấm nút bên trái để chọn lại mức mong muốn sau khi cập nhật.

## Kiểm tra nhanh trên đồng hồ

1. Mở bảng giá và bấm nút trái để chọn **20%**.
2. Xoay núm xuống vài dòng rồi xoay lên. Danh sách cần di chuyển mà không hiện thông báo độ sáng.
3. Bấm nút dưới bên trái một lần. Màn hình cần hiện **Độ sáng 3/8 · 10%**. Bấm nút trên một lần để về **20%**.
4. Mở chi tiết một mã hoặc mục **Giao diện**, thử cuộn lại. Thoát rồi mở VNStock để kiểm tra mức sáng vẫn là **20%**.

**Phạm vi kiểm thử** · Đã mô phỏng tín hiệu lên xuống, các lần nhấn nút, chuyển trang và mở lại ứng dụng. Chưa kiểm tra trên Balance 3 thật. Nếu vẫn gặp lỗi, hãy ghi lại phiên bản firmware cùng phản hồi khi xoay núm và khi bấm từng nút bên trái.

## Xem giá và quản lý danh mục

1. Trong phần cài đặt VNStock trên Zepp, thêm tối đa **50 mã** và nhập số lượng, giá vốn nếu muốn xem lãi lỗ. Bạn có thể ghim và sắp xếp lại danh sách.
2. Trên đồng hồ, mở bảng giá rồi chạm vào một mã để xem chi tiết. Chọn **Giao diện** để đổi giữa [20 mẫu hiển thị](../docs/giao-dien-1.4.0.pdf).
3. Để tập trung vào một hoặc hai mã, kéo xuống cuối bảng giá và chọn **Live Jungle 1s**. Bảng này yêu cầu cập nhật mỗi giây khi mở. Tốc độ nhận giá còn tùy nguồn dữ liệu, mạng và kết nối với điện thoại.

## Cài bản 1.8.1 Beta

<p align="center">
  <img src="amazfit-balance-3.png" width="260" alt="Mã QR cài riêng VNStock 1.8.1 Beta cho Amazfit Balance 3">
</p>

1. Mở [mã QR riêng của bản 1.8.1](amazfit-balance-3.png) trên màn hình khác và kiểm tra kết nối giữa Zepp với Balance 3.
2. Nếu chưa bật chế độ nhà phát triển, vào **Zepp → Hồ sơ → Cài đặt → Giới thiệu** và chạm liên tiếp 7 lần vào biểu tượng Zepp.
3. Vào **Hồ sơ → Amazfit Balance 3 → Chế độ nhà phát triển → + → Quét**. Quét mã ở trên rồi xác nhận cài đặt. Nếu đang dùng VNStock, hãy cập nhật trực tiếp để hạn chế mất dữ liệu.
4. Mở VNStock trên đồng hồ, vào **Giao diện**, cuộn xuống cuối danh sách và kiểm tra dòng **VNStock 1.8.1**.

Gói thử nghiệm ghi thời hạn **48 giờ kể từ lúc đóng gói**, đến **12:29 ngày 01/01/2027** (giờ Việt Nam). Mã QR ở trang này luôn trỏ đến bản 1.8.1. Để lấy bản mới nhất, dùng [mã QR chung của VNStock](../amazfit-balance-3.png).
