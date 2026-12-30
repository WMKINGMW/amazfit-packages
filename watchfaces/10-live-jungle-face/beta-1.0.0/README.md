# Live Jungle 1.2.0 · Balance 3

[Danh sách mặt đồng hồ](../../) · [Trang Live Jungle](../) · [Mini app Jungle Stock](../../../apps/jungle-stock/)

10 giao diện Summit Ten trong một gói mặt đồng hồ riêng. Nền 480 × 480 của từng giao diện được giữ nguyên. Dải rừng có ba lớp thông lay theo gió, chim bay ngang đỉnh núi và đốm sáng giữa tán cây. Chuyển động lặp 5 giây, 12 khung hình/giây. Khi mở menu hoặc tạm dừng mặt, mã xử lý yêu cầu dừng hoạt ảnh. AOD chỉ hiện giờ và phút. Hoạt ảnh và đọc dữ liệu có thể tăng mức tiêu thụ pin.

![Mô phỏng Live Jungle](jungle.gif)

[Xem video 10 mẫu](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/watchfaces/10-live-jungle-face/beta-1.0.0/jungle.mp4) · [Xem ảnh 10 mẫu](themes.png) · [Bảng 93 lựa chọn](Data.md)

## Cài đặt

Trong Zepp, chọn Balance 3 → Developer Mode → + → Scan. [Hướng dẫn bật chế độ nhà phát triển](https://docs.zepp.com/docs/guides/tools/zepp-app/). Nếu dùng cổ phiếu, cập nhật VNStock trực tiếp để hạn chế mất danh mục cũ. Gói mặt có ID riêng nên vẫn có thể giữ Summit Ten. Cả hai là bản thử nghiệm, gói preview ghi thời hạn 48 giờ.

| Mặt đồng hồ | Ứng dụng báo giá |
|---|---|
| <img src="amazfit-balance-3.png" width="250" alt="QR 10 Live Jungle face"> | <img src="../../../apps/vnstock-watch/amazfit-balance-3.png" width="250" alt="QR VNStock mới nhất"> |
| [10 Live Jungle face 1.2.0](amazfit-balance-3.zip) | [VNStock](../../../apps/vnstock-watch/amazfit-balance-3.zip) |

## Dùng 1 hoặc 2 mã

1. Trên đồng hồ, mở VNStock, cuộn xuống cuối danh sách và chọn **Live Jungle 1s**. Chọn **+ Nhập mã**, gõ 3–5 chữ hoặc số, nhấn **Lưu**. Có thể thêm mã thứ hai. Để bỏ một mã trong cặp, chạm Đổi → Xóa → Lưu. Hai mã lưu riêng với danh mục. Nếu chưa chọn, mặt có thể đọc hai mã đã xuất từ VN Pulse.
2. Trở về mặt đồng hồ. Nhấn giữ khoảng 0,44 giây tại bất cứ ô nào trong ba ô trên và sáu ô dưới rồi thả. Chạm đôi vào ô cũng mở menu. Chọn trang **VNStock**. Dùng Price 1 và Price 2 để tách riêng hai ô, Both prices để ghép chung. Change và Both % hiển thị mức thay đổi so với tham chiếu. Ref hiển thị giá tham chiếu. Last sync hiển thị thời gian cập nhật theo đồng hồ.
3. Chạm một lần vào ô cổ phiếu để mở trang Live Jungle 1s của VNStock. Có thể đổi mã ngay trên trang đó. Nếu firmware không cho nhảy thẳng, mở trang từ VNStock. Chạm đôi dấu hai chấm giữa giờ và phút để chuyển qua 10 giao diện. Các lựa chọn ô được dùng chung.
4. Giá theo nghìn đồng, TC là giá tham chiếu khi chưa có giá khớp. Dấu * cho biết bản lưu đã quá 5 giây hoặc thiếu mốc cập nhật. Gạch ngang cho biết chưa đọc được dữ liệu. Last sync là giờ cập nhật bản lưu, không phải giờ khớp lệnh.

![Trang VNStock mô phỏng](menu.png) ![Ví dụ hiển thị](prices.png)

## Nhịp cập nhật

- Khi mở **Live Jungle 1s**, VNStock thử hỏi nguồn VPS mỗi giây cho cả hai mã trong một lượt. Nếu còn yêu cầu đang chạy thì bỏ qua nhịp đó. Lỗi mạng sẽ giãn nhịp. Thời điểm nguồn thay đổi giá phụ thuộc thị trường, nguồn, Zepp và Bluetooth.
- Trên mặt đồng hồ, chỉ khi có ô cổ phiếu và màn hình đang mở, mặt đọc bản lưu từ VNStock mỗi giây. VNStock lưu sau khi nhận dữ liệu đầu tiên, mỗi 15 giây trong lúc mở bảng trực tiếp và khi thoát. Có thể bật **Cập nhật nền** trong VNStock để thử cập nhật theo phút trong khung giờ giao dịch các ngày trong tuần, tùy quyền và trạng thái màn hình.
- [Zepp OS giới hạn dịch vụ nền](https://docs.zepp.com/docs/guides/framework/device/app-service/) nên không bảo đảm có dữ liệu mạng mới mỗi giây trên mặt. [Đọc tệp giữa ứng dụng và mặt](https://github.com/orgs/zepp-health/discussions/491) cũng phụ thuộc firmware. Tệp chia sẻ chỉ gồm mã, giá, tham chiếu, cờ giá ước tính và thời gian. Mặt không đọc số dư, số lượng hay giá vốn.
- Đã biên dịch với Zeus cho ba mã thiết bị Balance 3 và kiểm tra trong mô phỏng. Chưa thử trên đồng hồ thật. Giá và chỉ số trong ảnh, video đều minh họa.

## Heart · Lịch sử 12 giờ

Nhấn giữ ô dữ liệu, chọn trang Heart (11). Chọn **Pulse 60M** (ô đầu) hoặc **Pulse 12H** (ô thứ hai). Cả hai vẽ đường 40–180 BPM theo phút, ngắt khi thiếu mẫu. Chạm để xem 12 giờ. BPM trên tiêu đề lấy số đo gần nhất của cảm biến. HR 12H hiển thị cột trung bình mỗi 30 phút. Chạm để phóng to, chạm lại để đóng. Số cạnh trái tim là lần đo gần nhất. Không có số đo thì không thêm mẫu.
