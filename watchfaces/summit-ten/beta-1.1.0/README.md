# Summit Ten 1.1.0 Beta · Amazfit Balance 3

Một gói cài chứa 10 giao diện 480 × 480. Mỗi giao diện có 9 ô đổi được. [Xem bảng 81 lựa chọn và nguồn dữ liệu](Data.md) · [Xem 10 giao diện](summit-ten.png) · [Xem thử 81 lựa chọn](options.png)

## Đổi từng ô

1. Giữ khoảng 0,44 giây rồi thả khi menu hiện ra. Có thể chọn cả ba ô phía trên và sáu ô phía dưới. Nếu hệ thống mở màn chọn mặt, chạm đôi vào ô cần sửa.
2. Dùng hai mũi tên ở dưới để chuyển nhóm. Chạm vào một mục để lưu vào đúng ô đó. Viền xanh đánh dấu mục đang dùng. Dấu × đóng menu và giữ nguyên lựa chọn. Có thể đặt cùng một chỉ số vào nhiều ô.
3. Chạm đôi dấu hai chấm giữa giờ và phút để chuyển giao diện. Cả 10 giao diện dùng chung 9 lựa chọn và giữ nguyên khi đổi nền. Màn hình luôn sáng chỉ hiện giờ và phút.

Ví dụ muốn thay ba ô trên bằng Stress, HRV và SpO₂, lần lượt mở từng ô, chuyển đến **Health** và chọn mục tương ứng. Muốn khôi phục, chọn **Outdoors → Sunrise**, **Weather → Temp + H/L**, **Outdoors → Sunset**. Chọn Temp + H/L ở bất cứ ô nào đều hiện ba mức nhiệt trong ô đó.

![Ví dụ mô phỏng](custom.png) ![Menu Health](menu.png)

## Cài bằng Zepp

Cập nhật trực tiếp nếu có thể để giữ cấu hình cũ. Bản 1.1 đọc sáu lựa chọn bản 1.0 nếu Zepp giữ lại tệp cài đặt. Gỡ mặt cũ có thể xóa các lựa chọn. Gói preview ghi thời hạn 48 giờ, hãy quét sớm.

- Vào Hồ sơ → Cài đặt → Giới thiệu. Chạm 7 lần vào biểu tượng Zepp để bật [Developer Mode](https://docs.zepp.com/docs/guides/tools/zepp-app/).
- Chọn Balance 3 → Developer Mode → dấu cộng → Scan và quét mã dưới đây. Sau khi đồng bộ, chọn Summit Ten.

![Mã QR cài Summit Ten 1.1](amazfit-balance-3.png)

## Dữ liệu và giới hạn

- Đã đối chiếu đủ 46 mục hiển thị trong [bảng dữ liệu mặt đồng hồ Zepp OS](https://docs.zepp.com/docs/watchface/api/hmUI/widget/data_type/). Tám mục chỉ dùng làm phím tắt IMG_CLICK không phải chỉ số đo. Có thêm 31 lựa chọn dùng hmSensor và 4 chỉ báo trạng thái hệ thống. Không phải tất cả 81 lựa chọn đều là cảm biến riêng biệt.
- [Balance 3](https://docs.zepp.com/docs/reference/related-resources/device-list/) có ba mã thiết bị 11141376, 11141377 và 11141379. LT heart và LT pace cần API 4.4. AQI chỉ có cho thành phố ở Trung Quốc đại lục. Những mục firmware báo không hỗ trợ được làm mờ. Khi chưa đo, chưa đồng bộ hoặc API thiếu dữ liệu, có thể thấy ô trống hoặc gạch ngang. Một số firmware có thể trả số mặc định. Các trạng thái hệ thống hiện ON khi đang kích hoạt. BT LOST báo mất kết nối.
- BioCharge dùng chỉ số năng lượng của Amazfit. Min HR, Max HR và Avg HR tính từ các mẫu nhịp tim theo phút trong ngày do đồng hồ cung cấp. Điểm ngủ, ngủ sâu và khung giờ lấy từ bản ghi Zepp. PAI lịch sử dùng 6 ngày trước. Các mục phụ chỉ được đọc khi có ô đang dùng, khi trở lại màn hình và định kỳ 15 giây lúc mặt đang mở.
- Dự báo và giờ mặt trời phụ thuộc cập nhật thời tiết Zepp. World 1–3 dùng danh sách giờ thế giới đã cài. Lunar CN là lịch âm Trung Quốc của thiết bị. Tên bài, nghệ sĩ và thành phố dài sẽ được rút gọn. Mặt đồng hồ chỉ lưu mã giao diện và lựa chọn ô, không lưu lịch sử sức khỏe hay gửi dữ liệu lên mạng.
- Đã build bằng Zeus và chạy kiểm thử mô phỏng 9 × 81 trường hợp. Chưa thử trực tiếp trên đồng hồ. Mọi con số trong ảnh là minh họa.
