# Ảnh minh chứng mạng

Ảnh được sắp xếp theo thiết bị và chức năng; tên tệp mô tả nội dung để dễ tra cứu.

| Nhóm | Minh chứng |
|---|---|
| Sơ đồ | [Topology toàn mạng](topology.png) |
| Switch | [VLAN/trunk CORE](switches/core-vlans-trunks.png) · [VLAN/trunk tầng 1](switches/floor1-vlans-trunks.png) |
| Router | [Định tuyến và ping REST](routers/rest-routing-ping.png) · [MAIN ping sang REST](routers/main-to-rest-ping.png) |
| Máy khách | [DHCP tầng 1](clients/floor1-dhcp.png) · [Tracert REST → Server](clients/rest-to-server-traceroute.png) · [Web tại REST](clients/rest-http.png) · [Email tại REST](clients/rest-email-received.png) |
| Server — bổ sung | [IPv4 tĩnh](../configs/server/01_IP.png) · [Danh sách DHCP pool](../configs/server/02_DHCP.png) |
| Server — cấu hình dịch vụ | [IP](server/01_Server_IP.png) · [DHCP](server/04_DHCP_serverPool.png) · [Danh sách pool](server/09_DHCP_DanhSachCuoi.png) · [DNS](../configs/server/03_DNS.png) · [Email](../configs/server/05_EMAIL.png) · [HTTP](../configs/server/04_HTTP.png) |
| Công cụ Python | [Chạy CSV hợp lệ](tool/valid-csv-run.png) · [Cấu hình REST sinh ra](tool/rest-generated-config.png) · [Minh chứng CLO4 của TV5](../tool/evidence/README.md) |

Ảnh CLI là phần kết quả hiển thị tại thời điểm chụp, không phải bản xuất running-config đầy đủ. Hai ảnh của công cụ trong `tool/` ở đây minh họa đầu ra Python, không phải cấu hình đọc từ thiết bị.
