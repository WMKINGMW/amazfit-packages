# Summit Ten · Amazfit Balance 3

Một mặt đồng hồ 480 × 480 với 10 giao diện. Phiên bản thử nghiệm 1.0.0 cho ba mã thiết bị 11141376, 11141377 và 11141379.

## Cài bằng Zepp

1. Vào Hồ sơ → Cài đặt → Giới thiệu, chạm 7 lần vào biểu tượng Zepp để bật [chế độ nhà phát triển](https://docs.zepp.com/docs/guides/tools/zepp-app/).
2. Chọn Balance 3 → Developer Mode → dấu cộng → Scan. Quét QR dưới đây. Giữ điện thoại kết nối với đồng hồ đến khi đồng bộ xong. Đây là gói preview có trường thời hạn 48 giờ, nên quét sớm.
3. Chọn Summit Ten làm mặt đang dùng. Không cần cài thêm ứng dụng trên đồng hồ.

![QR Summit Ten](amazfit-balance-3.png)

## Thao tác

- Chạm hai lần nhanh vào dấu hai chấm giữa giờ và phút, cách nhau tối đa 400 ms. Sau Prism sẽ quay lại Evergreen.
- Nhấn một ô phía dưới khoảng 0,44 giây và thả khi thấy vạch sáng. Chỉ ô đó chuyển sang chỉ số tiếp theo. Khi vạch còn sáng, chạm một lần để chuyển tiếp. Dừng 3,2 giây để kết thúc. Nếu đồng hồ mở màn chọn mặt khi nhấn giữ, dùng chạm đôi vào ô.
- Sáu lựa chọn được dùng chung cho cả 10 giao diện. Mặt đồng hồ lưu số thứ tự giao diện và sáu lựa chọn trong bộ nhớ cục bộ. Màn hình luôn sáng chỉ hiện giờ và phút.

## Nguồn dữ liệu

Giờ, thứ, ngày, pin, nhiệt độ hiện tại, cao nhất và thấp nhất, bình minh, hoàng hôn và các chỉ số bên dưới đều lấy qua Zepp OS. Đồng bộ thời tiết và vị trí trong Zepp. BioCharge là chỉ số năng lượng của Amazfit. Mặt không tự tính stress, không tự khởi động phép đo và không gửi thông tin sức khỏe ra ngoài.

Các ô lần lượt có thể chọn BioCharge, số bước, calo, nhịp tim, VO₂ max, độ cao, stress, SpO₂, HRV, mức sẵn sàng, PAI 7 ngày, giấc ngủ, quãng đường, giờ đứng, phút đốt mỡ, tầng đã leo, giờ phục hồi và tải tập luyện. Tùy [firmware và thiết bị](https://docs.zepp.com/docs/watchface/api/hmUI/widget/data_type/), một số chỉ số có thể không khả dụng. Mặt bỏ qua mục hệ thống báo không hỗ trợ khi chuyển ô. Khi thiếu số đo, widget có thể trống hoặc hiện gạch ngang. Dữ liệu thời tiết và sức khỏe phụ thuộc vào lần đồng bộ hoặc đo gần nhất.

Đã kiểm tra bằng mô phỏng JavaScript và đóng gói bằng Zeus. Chưa kiểm tra trên đồng hồ thật. Ảnh bên dưới là mô phỏng với số minh họa.

![10 giao diện Summit Ten](summit-ten.png)
