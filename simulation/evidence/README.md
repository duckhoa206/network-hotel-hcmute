# Ảnh minh chứng TV1

Tám ảnh dưới đây do thành viên cung cấp, được sao chép nguyên byte từ bộ ảnh TV1 và đổi tên theo nội dung. Chúng ghi nhận trạng thái quan sát trong ảnh; chưa có bằng chứng nối từng ảnh với đúng phiên của `../N06_FINAL.pkt` đang nộp. Không dùng các ảnh này để thay thế running-config đầy đủ hoặc ảnh cấu hình Server.

| Ảnh | Tên nguồn | Nội dung quan sát |
|---|---|---|
| [Topology](topology.png) | `1.png` | Bố trí hai router, bảy switch, Server và các PC theo khu vực/VLAN. Một số liên kết phía router màu đỏ; ảnh chỉ minh họa bố trí, chưa xác nhận mạng hoạt động đầy đủ. |
| [VLAN và trunk CORE](core-vlans-trunks.png) | `3.png` | CORE có VLAN 10–50, 55, 70, 80, 90; cổng access Fa0/6–Fa0/9; trạng thái trunk Fa0/1–Fa0/5. Không phải bản running-config. |
| [VLAN và trunk F1](floor1-vlans-trunks.png) | `4.png` | F1 có Fa0/1 thuộc VLAN 10, trunk Fa0/23 và Fa0/24. |
| [Định tuyến và ping REST](rest-router-routing-ping.png) | `8.png` | REST có G0/0 10.6.1.193, G0/1 10.6.2.34, tuyến mặc định qua 10.6.2.33; ping 10.6.2.33 đạt 5/5 tại thời điểm chụp. |
| [DHCP F1](floor1-dhcp.png) | `9PC1.png` | PC-F1 nhận 10.6.0.130/26, gateway 10.6.0.129, DHCP/DNS 10.6.2.18. Phần cuối output bị cắt; các trường IPv4 nêu trên vẫn đọc được. |
| [Tracert REST → Server](rest-to-server-traceroute.png) | `10.png` | PC-REST tới 10.6.2.18 qua 10.6.1.193 → 10.6.2.33 → 10.6.2.18, Trace complete. |
| [HTTP từ REST](rest-http.png) | `11.png` | Trình duyệt PC-REST mở `http://www.nhom06.local`, hiển thị trang Khách sạn N06. |
| [Email nhận tại REST](rest-email-received.png) | `12.png` | PC-REST hiển thị thư từ tài khoản mô phỏng `letan@nhom06.com`, tiêu đề Test T13 - REC to REST. Ảnh chỉ chứng minh thư đang hiển thị, chưa xác nhận toàn bộ luồng REC → REST → MGR trên bản nộp. |

Các ảnh chưa chọn vẫn được giữ nguyên tại nguồn:

- `2.png`: DNS Server trên N06-SRV là `0.0.0.0`, không khớp giá trị yêu cầu `10.6.2.18`.
- `5.png`: CORE đang có Root Port Fa0/2 cho VLAN 10 và 20, không thể dùng làm bằng chứng CORE là Root Primary theo quy hoạch.
- `7.png`: thiếu phần kết quả bảng định tuyến MAIN; không dùng để xác nhận tuyến tĩnh đã đủ.
- `7.1.png`: ping chỉ đạt 4/5 (80%), chưa phải bằng chứng phép thử đạt hoàn toàn.
- `6.png`: ảnh cắt topology, trùng vai trò với ảnh toàn cảnh.
