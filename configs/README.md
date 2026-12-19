# Cấu hình thiết bị — Nhóm 06

Thư mục chứa 9 bản `show running-config` và 5 ảnh cấu hình Server-PT.

| Thư mục | Nội dung |
|---|---|
| `routers/` | N06-R-MAIN, N06-R-REST — mỗi router một tệp running-config. |
| `switches/` | N06-SW-CORE, N06-SW-F1 đến F5 và N06-SW-REST — mỗi switch một tệp running-config. |
| `server/` | `01_IP.png`, `02_DHCP.png`, `03_DNS.png`, `04_HTTP.png`, `05_EMAIL.png`. |

Cả 9 tệp cấu hình hiện có hostname đúng tên thiết bị và kết thúc bằng `end`. Hai bản router có nguồn từ bàn giao TV3; chưa xác minh nguồn xuất của cả 9 tệp so với bản `simulation/N06_FINAL.pkt` hiện tại. Khi đối chiếu mô hình cuối, dùng `show running-config`; trên switch kiểm tra thêm `show vlan brief`, `show interfaces trunk` và `show spanning-tree` để xác nhận trạng thái hoạt động.

Ảnh DHCP hiển thị đủ 10 pool, bao gồm `serverPool`. Cần kiểm tra trực tiếp subnet mask của 9 pool còn lại vì cột mask trong ảnh bị rút gọn.

Các tệp này là bản cấu hình thiết bị, khác với lệnh VLAN/access do công cụ Python sinh. Ảnh kiểm thử bổ sung nằm trong thư mục `evidence/` ở gốc repository; mã nguồn công cụ nằm trong `tool/`.
