# Phát hành VNStock cho Balance 3

1. Đặt gói `amazfit-balance-3.zip` vào `apps/vnstock-watch/beta-X.Y.Z/` cho bản thử nghiệm hoặc `apps/vnstock-watch/vX.Y.Z/` cho bản chính thức. Dùng đúng phiên bản trong `app.json` và tăng `version.code` cho mỗi lần phát hành.
2. Đẩy thư mục lên `main`. [GitHub Actions](https://github.com/WMKINGMW/amazfit-packages/actions/workflows/vnstock.yml) kiểm tra cả hai thành phần của gói, chọn phiên bản có `version.code` cao nhất và đồng bộ ZIP, hai README cùng `index.json`.
3. Kiểm tra phiên chạy và đối chiếu gói tải từ QR với gói vừa phát hành. GitHub có thể lưu tạm nội dung cũ trong vài phút.

Mã QR trong hướng dẫn dùng địa chỉ cố định dưới đây. Giữ nguyên tệp PNG ở thư mục gốc của ứng dụng. Nếu cần mã riêng cho một phiên bản, đặt mã đó trong thư mục phiên bản tương ứng.

```text
zpkd1://raw.githubusercontent.com/WMKINGMW/amazfit-packages/main/apps/vnstock-watch/amazfit-balance-3.zip
```

Để đồng bộ thủ công, chạy `python3 scripts/sync_vnstock.py` từ thư mục gốc sau khi commit gói mới. Kiểm tra `git diff` và commit các thay đổi trước khi đẩy lên `main`.
