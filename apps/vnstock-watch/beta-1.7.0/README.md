# VNStock 1.7.0 Beta · Amazfit Balance 3

**Chỉnh độ sáng bằng hai nút bên trái ngay khi xem bảng giá.** Bấm nút trên để tăng sáng khi ra ngoài trời, bấm nút dưới để giảm sáng trong phòng. Bạn có thể tiếp tục xem mã đang theo dõi mà không cần mở bảng điều khiển của đồng hồ.

[Quét mã cài bản 1.7.0](#cài-bản-170-beta) · [Tải ZIP 1.7.0](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/apps/vnstock-watch/beta-1.7.0/amazfit-balance-3.zip) · [Hướng dẫn danh mục và bản mới nhất](../)

<p align="center">
  <img src="../docs/carbon-cam.png" width="680" alt="Bảng giá VNStock và trang chi tiết FPT với số liệu minh họa trên giao diện Carbon cam">
</p>

## Cách dùng hai nút bên trái

| Thao tác khi mở VNStock | Kết quả |
| --- | --- |
| Bấm ngắn nút trên bên trái **UP** | Tăng một mức, tối đa 100%. |
| Bấm ngắn nút dưới bên trái **DOWN** | Giảm một mức, thấp nhất 20%. |
| Xoay núm hoặc vuốt màn hình | Cuộn để xem thêm mã và các mục bên dưới. |
| Bấm **BACK** | Quay lại như trước. |

Mỗi lần bấm, đồng hồ hiện thông báo ngắn, chẳng hạn **Độ sáng 3/5 · 60%**. Chỉ thao tác bấm ngắn UP hoặc DOWN được gán cho độ sáng. VNStock không gán thao tác nhấn giữ.

| Mức | 1/5 | 2/5 | 3/5 | 4/5 | 5/5 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Độ sáng | 20% | 40% | 60% | 80% | 100% |

**Nếu đồng hồ đang ở 53%**, bấm UP một lần để lên 60%, bấm UP lần nữa để lên 80%. Nếu bắt đầu ở 53% và bấm DOWN, độ sáng sẽ về 40%. Khi đã ở 100%, bấm UP sẽ giữ nguyên mức đó. Nếu đồng hồ đang dưới 20%, bấm DOWN sẽ giữ nguyên độ sáng hiện tại để tránh làm màn hình sáng hơn.

## Khi chuyển trang hoặc thoát ứng dụng

- **Khi mới mở**, VNStock dùng độ sáng hiện tại của đồng hồ. Nếu bạn không bấm hai nút này, ứng dụng giữ nguyên chế độ chỉnh sáng.
- **Khi chọn một mức**, VNStock tạm tắt chế độ sáng tự động nếu chế độ này đang bật. Mức bạn chọn được dùng chung cho bảng giá, chi tiết mã, màn chọn giao diện và Live Jungle 1s, kể cả lúc nhập mã.
- **Khi tạm dừng hoặc thoát**, VNStock khôi phục độ sáng và chế độ tự động trước khi bạn chỉnh. Khi quay lại trong cùng phiên, ứng dụng áp dụng lại mức đã chọn. Lựa chọn này không được lưu cho lần khởi động mới.
- **Khi hạ cổ tay**, tính năng [giữ màn hình sáng từ bản 1.6.0](../beta-1.6.0/) vẫn hoạt động. Để tiết kiệm pin, hãy giảm độ sáng hoặc thoát về mặt đồng hồ khi xem xong.

## Xem giá và quản lý danh mục

1. Trong phần cài đặt VNStock trên Zepp, thêm tối đa **50 mã** và nhập số lượng, giá vốn nếu muốn xem lãi lỗ. Bạn có thể ghim và sắp xếp lại danh sách.
2. Trên đồng hồ, mở bảng giá rồi chạm vào một mã để xem chi tiết. Chọn **Giao diện** để đổi giữa [20 mẫu hiển thị](../docs/giao-dien-1.4.0.pdf).
3. Để tập trung vào một hoặc hai mã, kéo xuống cuối bảng giá và chọn **Live Jungle 1s**. Bảng này yêu cầu cập nhật mỗi giây khi mở. Tốc độ nhận giá còn tùy nguồn dữ liệu, mạng và kết nối với điện thoại.

## Cài bản 1.7.0 Beta

<p align="center">
  <img src="amazfit-balance-3.png" width="260" alt="Mã QR cài riêng VNStock 1.7.0 Beta cho Amazfit Balance 3">
</p>

1. Mở [mã QR riêng của bản 1.7.0](amazfit-balance-3.png) trên màn hình khác và kiểm tra kết nối giữa Zepp với Balance 3.
2. Nếu chưa bật chế độ nhà phát triển, vào **Zepp → Hồ sơ → Cài đặt → Giới thiệu** và chạm liên tiếp 7 lần vào biểu tượng Zepp.
3. Vào **Hồ sơ → Amazfit Balance 3 → Chế độ nhà phát triển → + → Quét**. Quét mã ở trên rồi xác nhận cài đặt. Nếu đang dùng VNStock, hãy cập nhật trực tiếp để hạn chế mất dữ liệu.
4. Mở VNStock trên đồng hồ, vào **Giao diện**, cuộn xuống cuối danh sách và kiểm tra dòng **VNStock 1.7.0**.

Gói thử nghiệm ghi thời hạn **48 giờ kể từ lúc đóng gói**, đến **09:53 ngày 01/01/2027** (giờ Việt Nam). Mã QR ở trang này luôn trỏ đến bản 1.7.0. Để lấy bản mới nhất, dùng [mã QR chung của VNStock](../amazfit-balance-3.png).

## Nếu gặp vấn đề

| Hiện tượng | Cách kiểm tra |
| --- | --- |
| Bấm nút mà bảng giá vẫn cuộn | Kiểm tra phiên bản ở cuối mục **Giao diện**, sau đó thử bấm ngắn từng nút khi VNStock đang mở. |
| Hiện **Không chỉnh được độ sáng** | Thoát VNStock, kiểm tra cài đặt độ sáng trên đồng hồ rồi mở lại ứng dụng. |
| Màn hình vẫn sáng sau khi hạ tay | VNStock giữ màn hình sáng khi đang mở. Thoát về mặt đồng hồ để dùng lại thời gian tắt màn hình của hệ thống. |
| Giá hiển thị kèm **Bản lưu** | Kiểm tra thời gian cập nhật, kết nối Bluetooth và mạng trên điện thoại, sau đó mở lại Zepp. |

**Phạm vi kiểm thử** · Đã kiểm tra gói cài cho Balance 3 và mô phỏng thao tác bấm liên tiếp, chuyển trang, tạm dừng, khôi phục độ sáng thủ công và tự động. Chưa xác nhận trên đồng hồ thật.
