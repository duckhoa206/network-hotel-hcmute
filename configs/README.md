# Cấu hình thiết bị

- `routers/`: hai bản `show running-config` từ bàn giao TV3, giữ nguyên nội dung; cần đối chiếu nếu mô hình FINAL đã thay đổi.
- `switches/`: bảy tệp khung đúng tên thiết bị, **chưa có output running-config**. Mở từng switch trong FINAL, chạy `enable` và `show running-config`, rồi thay nội dung tệp bằng output đầy đủ đến `end`.
- `server/`: năm ảnh IP, DHCP, DNS, HTTP và Email, đặt tên theo thứ tự 01–05.

Các ảnh minh chứng còn lại nằm tại [evidence/](../evidence/README.md). Tập lệnh cấu hình đầu vào của TV2 và kết quả sinh từ tool không được dùng thay cho bản xuất running-config.
