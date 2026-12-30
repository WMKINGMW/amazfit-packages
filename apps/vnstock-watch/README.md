# VNStock cho Amazfit Balance 3

Theo dõi tối đa **50 mã cổ phiếu Việt Nam**, xem biến động trong phiên và kiểm tra lãi lỗ danh mục ngay trên cổ tay. Bạn quản lý danh sách và giá vốn trong Zepp trên điện thoại.

**Zepp OS Mini Program** · [Cài đặt](#cài-đặt-và-cập-nhật) · [Chỉnh độ sáng](#chỉnh-độ-sáng-bằng-hai-nút-bên-trái) · [Thiết lập danh mục](#thiết-lập-danh-mục) · [Xem 20 giao diện (PDF)](beta-1.9.0/giao-dien-1.9.0.pdf)

<p align="center">
  <img src="beta-1.9.0/buong-lai.png" width="680" alt="Giao diện Buồng lái với tổng giá trị danh mục, biểu đồ 20 phiên và màn hình chi tiết cổ phiếu FPT. Số liệu minh họa.">
</p>

**[VNStock 1.9.2 Beta](beta-1.9.2/)** giảm ghi bộ nhớ khi giá đứng yên và giữ mức sáng đã chọn. Bảng giá vẫn yêu cầu dữ liệu mỗi giây khi kết nối bình thường.

Ứng dụng hiển thị điểm và nhận định ở giữa từng dòng bảng giá trên cả 20 giao diện. Mở chi tiết mã để xem đánh giá ngay dưới dòng biến động giá. Ở **18 Buồng lái**, hai mã đầu danh sách nằm cạnh nhau dưới biểu đồ, mỗi ô có điểm và nhãn riêng.

[Xem bảng giá và trang chi tiết](beta-1.9.0/bang-gia.png) · [Cách đọc năm mức điểm](beta-1.9.0/#cách-đọc-nhãn)

## Cài đặt và cập nhật

**Bản mới nhất · <!-- vnstock -->1.9.0 Beta<!-- /vnstock -->** · [Tải gói ZIP](https://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/apps/vnstock-watch/amazfit-balance-3.zip) · [Mở riêng mã QR](amazfit-balance-3.png)

<p align="center">
  <img src="amazfit-balance-3.png" width="235" alt="Quét bằng Zepp để cài bản VNStock mới nhất cho Amazfit Balance 3">
</p>

1. Mở mã QR trên một màn hình khác. Trên điện thoại, kiểm tra xem Zepp đã kết nối với **Amazfit Balance 3** chưa.
2. **Lần đầu cài đặt**, vào **Hồ sơ → Cài đặt → Giới thiệu** và chạm liên tiếp 7 lần vào biểu tượng Zepp để bật [Chế độ nhà phát triển](https://docs.zepp.com/docs/guides/tools/zepp-app/).
3. Quay lại **Hồ sơ**, chọn **Amazfit Balance 3 → Chế độ nhà phát triển → + → Quét**. Dùng trình quét của Zepp để quét mã trên và xác nhận cài đặt.
4. Khi đồng bộ xong, mở **VNStock** trong danh sách ứng dụng trên đồng hồ.

**Khi có bản mới**, quét lại cùng mã QR và cài trực tiếp lên bản đang dùng để hạn chế mất dữ liệu. Mã này luôn trỏ tới gói mới nhất, kể cả bản Beta. Các mã trong thư mục từng phiên bản chỉ cài đúng phiên bản đó.

## Chỉnh độ sáng bằng hai nút bên trái

**Bản 1.8.1 Beta sửa lỗi xoay núm làm thay đổi độ sáng.** Xoay núm hoặc vuốt để cuộn danh sách. Bấm ngắn **nút trên bên trái (UP)** để tăng sáng hoặc **nút dưới bên trái (DOWN)** để giảm sáng. Ứng dụng lưu mức vừa chọn cho lần mở sau.

| Mức | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Độ sáng | **1%** | **5%** | **10%** | 20% | 40% | 60% | 80% | 100% |

Ví dụ, chọn **5%** rồi thoát về mặt đồng hồ. Đồng hồ trở lại độ sáng và chế độ tự động trước đó. Mở lại VNStock, ứng dụng tự dùng **5%**. Bấm UP một lần sẽ lên **10%** và lưu ngay mức mới. Nếu trước đó xoay núm đã làm thay đổi mức lưu, hãy bấm nút trái để chọn lại độ sáng mong muốn.

[Cách kiểm tra núm xoay](beta-1.8.1/#kiểm-tra-nhanh-trên-đồng-hồ) · [Tải bản 1.9.2](beta-1.9.2/)

## Tự giữ sáng từ bản 1.6.0

VNStock tự giữ màn hình sáng trong bảng giá, chi tiết mã, màn chọn giao diện và Live Jungle 1s, kể cả khi nhập mã và hạ tay. Không cần bật công tắc. Khi tạm dừng hoặc thoát, ứng dụng trả lại cài đặt màn hình của đồng hồ. Ví dụ, nếu đặt 8 giây thì mặt đồng hồ vẫn tắt sau 8 giây. Giữ sáng lâu tiêu hao pin nhanh hơn. [Chi tiết bản 1.6.0](beta-1.6.0/)

## Live Jungle 1s

Từ 1.5, mở VNStock trên đồng hồ, kéo xuống cuối bảng giá, chọn **Live Jungle 1s** và nhập riêng 1–2 mã. Bảng này thử lấy giá mỗi giây khi đang mở. Trên [10 Live Jungle face](../../watchfaces/10-live-jungle-face/beta-1.0.0/), nhấn giữ một ô và chọn VNStock. Mặt đọc giá lưu, dấu * cho biết bản lưu quá 5 giây. Chạm ô để mở bảng trực tiếp.

## Thiết lập danh mục

Trong Zepp trên điện thoại, mở phần cài đặt của **VNStock**.

| Thao tác | Cách thực hiện |
| --- | --- |
| Thêm mã | Nhập một hoặc nhiều mã vào **+ Thêm mã theo dõi**, ví dụ `FPT, VNM, HPG`. |
| Ghim và sắp xếp | Chọn **••• → Ghim** để đưa mã lên đầu. Giữ **☰** rồi kéo để đổi thứ tự. |
| Ghi nhận giao dịch mua | Chọn **+ Mua**, nhập mã, số cổ phiếu và giá mua bằng đồng, sau đó chọn **Lưu mua**. |
| Điều chỉnh số dư | Chọn **••• → Sửa vốn** để thay tổng số cổ phiếu và giá vốn bình quân. |

Ví dụ, nếu mua 100 cổ phiếu với giá 85.000 đồng mỗi cổ phiếu, nhập `100` và `85000`. VNStock ghi nhận vốn 8.500.000 đồng. Thao tác **Mua** chỉ cập nhật sổ theo dõi cá nhân, không gửi lệnh giao dịch.

## Đọc bảng giá trên đồng hồ

- **Giá và biến động** — Bảng giá dùng đơn vị nghìn đồng. Mức `85,00` tương ứng 85.000 đồng mỗi cổ phiếu. Phần trăm tăng giảm được tính so với giá tham chiếu.
- **Lãi lỗ** — VNStock so sánh giá trị hiện tại với giá vốn đã nhập, chưa tính phí và thuế. Chạm vào một mã để xem chi tiết.
- **Biểu đồ danh mục** — Ứng dụng dùng số cổ phiếu đang nắm giữ để tính giá trị danh mục qua các phiên có đủ dữ liệu. Biểu đồ không phản ánh lịch sử mua bán.
- **Giao diện** — Chọn **Giao diện** ở trang chủ hoặc **Đổi giao diện** cuối bảng giá để chọn mẫu 01–20. Lựa chọn này chỉ thay đổi cách hiển thị trong VNStock.

### Khi giá chưa cập nhật

Khi bảng giá đang mở, VNStock thử lấy giá mỗi giây. Độ trễ thực tế phụ thuộc vào nguồn dữ liệu, mạng, Zepp và Bluetooth. Nếu thấy **Bản lưu**, đồng hồ đang hiển thị dữ liệu từ lần đồng bộ trước. Kiểm tra thời gian hiển thị, kết nối điện thoại và mở lại Zepp để đồng bộ.
