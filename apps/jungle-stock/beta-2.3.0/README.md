# Jungle Stock 2.3.0 Beta · Balance 3

[Hướng dẫn đầy đủ](../) · [Ứng dụng](../../) · [Bản 2.2.0](../beta-2.2.0/)

![Mô phỏng ô 1D, ẩn số tiền và biểu đồ pin](preview.png)

| Quét bằng Zepp | Jungle Stock 2.3.0 |
| :---: | --- |
| <img src="amazfit-balance-3.png" width="224" alt="QR Jungle Stock 2.3.0"> | [Mở QR](amazfit-balance-3.png) · [Tải ZIP](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/apps/jungle-stock/beta-2.3.0/amazfit-balance-3.zip)<br>Zepp OS API 4.0 · Gói thử đến 02 giờ 05 ngày 02/01/2027 theo giờ Việt Nam. |

Cài đè để giữ danh mục, bố cục và thiết lập. Mã ứng dụng 1099973.

## Thao tác nhanh

| Thao tác | Kết quả |
| --- | --- |
| Nhấn phím Back hoặc Home ở mặt chính | Lần đầu hiện nhắc. Nhấn lại cùng phím trong 1,5 giây để thoát |
| Nhấn phím ở trang con | Quay lại một bước. Ở menu chỉnh ô, biểu đồ tim hoặc pin sẽ quay về mặt Jungle |
| Chạm ô Tổng danh mục | Chuyển giữa lãi/lỗ so với vốn và **1D** so với giá tham chiếu |
| Chạm đúp hoặc giữ ô | Sửa dữ liệu |
| Chạm nhanh ba lần vào ô tổng | Ẩn hoặc hiện tiền, vẫn thấy %. Đồng hồ nhớ lựa chọn và ẩn cả số lượng ở bảng giá |
| Chạm pin | Xem lịch sử 24 giờ, % hao mỗi giờ và ngày giờ dự kiến hết pin |
| Giữ pin | Chọn thời gian sáng và cách đo nhịp tim |

**1D** so sánh thị giá của số cổ phiếu hiện giữ với giá trị của cùng số lượng ở giá tham chiếu. Chỉ số này không cộng tiền đã bán hay điều chỉnh theo giờ mua trong ngày. Khi thiếu giá khớp hoặc tham chiếu, phần biến động 1D hiện `--`. Dấu * báo dữ liệu đã quá 5 giây, kể cả lúc app chủ động giảm tần suất.

## Cập nhật giá và cảnh báo

Lịch theo giờ Việt Nam từ thứ Hai đến thứ Sáu. App yêu cầu giá mỗi giây trong hai khung 09:00–11:30 và 13:00–15:00, mỗi phút trong giờ nghỉ trưa và mỗi 15 phút ngoài hai phiên. Cuối tuần chỉ làm mới khi mở lại màn hình xem giá, thay đổi thiết lập hoặc yêu cầu làm mới. Lịch chưa tự nhận ngày lễ. Khi màn hình tắt, app dừng hỏi giá.

Trong Zepp vào **••• → Cảnh báo**. Nhập một hoặc cả hai ngưỡng bằng đồng/CP. Giá khớp đầu tiên tạo mốc. Khi đang xem mặt Jungle hoặc trang giá và nhận được giá vượt ngưỡng trên hay xuống dưới ngưỡng dưới, đồng hồ rung và hiện mã. Giá vẫn nằm ngoài ngưỡng sẽ không gây rung lặp. App bỏ qua giá ước tính. Nếu giá vượt ngưỡng rồi quay lại trong lúc ngừng lấy giá, app có thể bỏ lỡ cảnh báo.

## Sổ giao dịch trong Zepp

- **Lịch sử** lưu 300 mục gần nhất từ bản 2.3.0. Chọn mã rồi **Hoàn tác gần nhất** để khôi phục số lượng, vốn và lãi/lỗ đã chốt trước giao dịch. Số dư cũ được giữ nguyên khi nâng cấp.
- **Phí / thuế** mặc định bằng 0. Tỷ lệ tự nhập áp dụng cho giao dịch mới. Phí mua cộng vào vốn, phí bán và thuế bán trừ vào tiền thu.
- **Sao lưu** lưu danh mục, ghim, số dư, lịch sử, cảnh báo và phí trong Zepp trên điện thoại hiện tại. Có thể quay về dữ liệu trước lần khôi phục. Gỡ app hoặc xóa dữ liệu Zepp có thể mất bản lưu.

![Mô phỏng quản lý mã và ngưỡng cảnh báo trên điện thoại](settings.png)

Ảnh dùng số liệu mô phỏng. Đã kiểm thử logic bằng mô phỏng. Chặn thoát chỉ áp dụng cho sự kiện Back và Home do hệ thống chuyển cho app. Cần kiểm chứng phím vật lý, rung và pin trên Balance 3.
