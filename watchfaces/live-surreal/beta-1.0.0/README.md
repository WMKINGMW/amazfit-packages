# Live Surreal · Amazfit Balance 3

**16 cảnh động · 480 × 480 · 9 ô tùy chỉnh · 91 lựa chọn**

[Video 64 giây](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/watchfaces/live-surreal/beta-1.0.0/surreal.mp4) · [Ảnh 16 mặt ở độ phân giải gốc](themes.png) · [Bảng dữ liệu](Data.md) · [Ví dụ tùy chỉnh](full-data.png)

![Mô phỏng 16 cảnh chuyển động](surreal.gif)

## Cài bản thử nghiệm 1.0.0

Trên điện thoại, mở **Zepp → Amazfit Balance 3 → Chế độ nhà phát triển → + → Quét**. Nếu chưa bật chế độ này, xem [hướng dẫn cài đặt](../../../README.md#cài-đặt-qua-zepp). Mã ứng dụng 1099919 cho phép giữ các bản Live Nature và Live Jungle trên cùng đồng hồ.

<img src="amazfit-balance-3.png" width="300" alt="QR cài Live Surreal">

[Tải gói ZIP](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/watchfaces/live-surreal/beta-1.0.0/amazfit-balance-3.zip) · [Mã SHA-256](SHA256SUMS)

Gói preview ghi thời hạn 48 giờ. Đã biên dịch bằng Zeus cho ba mã thiết bị Balance 3 và kiểm tra trong mô phỏng. Chưa thử trên đồng hồ thật. Dữ liệu trong ảnh và video là ví dụ minh họa.

## Thao tác

| Thao tác | Kết quả |
|---|---|
| Chạm đôi dấu **:** giữa giờ và phút | Chuyển sang cảnh kế tiếp. Sau mặt 20 sẽ quay về 05. |
| Nhấn giữ khoảng 0,44 giây hoặc chạm đôi vào một ô | Mở menu. Dùng mũi tên đổi trang, chạm vào mục muốn chọn hoặc nhấn × để đóng. |
| Chạm một lần vào ô HR 12H | Xem biểu đồ lớn. Chạm lần nữa để trở về. |
| Chạm một lần vào ô VNStock | Mở bảng giá nếu đã cài ứng dụng hỗ trợ. |

Đồng hồ lưu cảnh và 9 ô dùng chung. Khi mở menu, xem biểu đồ lớn hoặc tạm nghỉ, mặt yêu cầu dừng chuyển động. AOD chỉ hiện giờ và phút. Hoạt ảnh, cảm biến và cập nhật dữ liệu có thể làm tăng tiêu thụ pin.

## Biểu đồ nhịp tim 12 giờ

Nhấn giữ ô cần thay → từ trang đầu VNStock nhấn **←** một lần → trang **Heart** → **HR 12H**. Trên trang này, các mục nhịp tim cũ cũng được gom lại cho dễ tìm.

| Chọn mục | Xem nhanh | Chạm để mở |
|:---:|:---:|:---:|
| ![Trang Heart](heart-menu.png) | ![Ô HR 12H](heart-face.png) | ![Biểu đồ 12 giờ](heart-chart.png) |

- Ô nhỏ gồm 24 cột, mỗi cột là trung bình 30 phút. Màn hình lớn gồm 72 cột, mỗi cột là trung bình 10 phút. Số bên dưới là giá trị thấp nhất, trung bình và cao nhất tính từ các mẫu hợp lệ. Màu sắc biểu thị tương quan trong cửa sổ 12 giờ.
- Khi mặt đang hiện ô HR 12H, dữ liệu được đọc lại mỗi phút. Chế độ phóng to hiển thị ảnh chụp dữ liệu lúc mở. Mặt không chủ động bật đo liên tục.
- [Zepp OS HEART.today](https://docs.zepp.com/docs/watchface/api/hmSensor/sensorId/HEART/) cung cấp dữ liệu từ 0 giờ. Mặt dùng [giờ địa phương](https://docs.zepp.com/docs/watchface/api/hmSensor/sensorId/TIME/) để sắp mẫu và lưu cửa sổ 720 phút trên đồng hồ trong tệp riêng hr12.dat. Khi mở sau nửa đêm, mặt dùng phần hôm trước còn nằm trong bản lưu. Khoảng không có mẫu được để trống. Nếu toàn bộ cửa sổ thiếu dữ liệu, ô hiện hai dấu gạch. Mặt không gửi lịch sử nhịp tim ra ngoài.

## 16 cảnh

Số thứ tự giữ theo bộ demo gốc. Mỗi cảnh có 60 khung riêng, phát 15 khung/giây trong 4 giây. Mỗi lần chỉ chạy lớp hiệu ứng của cảnh đang xem. Màu giờ, hai chấm và phút đổi theo cảnh.

| Mẫu | Chuyển động |
|---|---|
| 05 · Chrome Mind | Mống mắt cơ khí xoay, vòng lấy nét đổi vị trí và tia quét chạy qua hai mắt. |
| 06 · Fusion Core | Ba vòng kim loại quay lệch pha, hồ quang plasma dao động hai bên lõi. |
| 07 · Synthwave | Đường lưới mở rộng theo phối cảnh, vệt đèn chạy về phía người xem. |
| 08 · Sky Citadel | Tàu nhỏ bay qua các tầng tháp, đèn cửa sổ và dòng thác thay đổi độc lập. |
| 09 · Cyber Tiger | Đồng tử co giãn, vằn sáng chạy dần từ mắt ra hai má. |
| 10 · Time Fracture | Hạt cát chảy ngược qua cổ bình giữa bánh răng và mảnh kính xoay. |
| 11 · Event Horizon | Vật chất bị cuốn vào hố đen, các cung sáng chuyển động quanh mép. |
| 12 · Twin Worlds | Vệ tinh lướt quanh phi hành gia, bụi sao trôi và vành hành tinh bắt sáng. |
| 13 · Star Squadron | Phi thuyền cánh cong với hai động cơ phản lực và loạt laser lướt qua. |
| 14 · Saber Duel | Năng lượng chạy dọc hai lưỡi kiếm, tia lửa văng từ điểm giao nhau. |
| 15 · Volt Rush | Tia điện bò dọc cánh tay, vệt tốc độ kéo dài phía sau. |
| 16 · Nova Queen | Hai xoáy sao quay ngược nhau trên lòng bàn tay. |
| 17 · Zeus | Sét phân nhánh hai bên, ánh mắt và mây lóe theo từng đợt. |
| 18 · Anubis | Vầng hào quang phát tia, đường vàng trên mặt nạ lần lượt sáng lên. |
| 19 · Jade Dragon | Râu rồng lượn theo gió, các luồng khí xanh cuộn ra từ mõm. |
| 20 · Solar Phoenix | Vệt lửa lan dọc hai cánh, tàn tro bốc lên quanh tâm sáng. |

## Dữ liệu và VNStock

Giữ đủ 90 lựa chọn trước đây cùng HR 12H. Khả năng hiển thị từng mục phụ thuộc cảm biến, firmware và dữ liệu đã đồng bộ. Xem [danh mục đầy đủ](Data.md).

Trong [VNStock](../../../apps/vnstock-watch/), vào **Live Jungle 1s** để chọn một hoặc hai mã. Trên mặt, nhấn giữ một ô và chọn Price 1, Price 2 hoặc Both prices. Mặt đọc bản lưu mỗi giây khi có ô giá và màn hình đang hoạt động. Dấu * báo bản lưu quá 5 giây hoặc thiếu mốc thời gian. Tốc độ nhận giá mới phụ thuộc ứng dụng, kết nối và quyền đọc tệp.
