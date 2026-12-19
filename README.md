# Nhóm 06 — Đề 6: Mạng khách sạn 5 tầng

Đây là bản tập hợp được sao chép có chọn lọc từ bài gốc. **Chưa đủ điều kiện xác nhận sẵn sàng nộp**: còn thiếu báo cáo tổng hợp, slide, video, bản xuất cấu hình từ mô hình cuối và đối chiếu ảnh Server với mô hình cuối.

## Tra cứu sản phẩm hiện có

| Vị trí | Nội dung và trạng thái |
|---|---|
| `simulation/N06_FINAL.pkt` | Bản sao duy nhất từ `final/N06_FINAL.pkt`, 98.971 byte; đã đối chiếu SHA-256. Chưa kiểm thử mô hình trong phiên chuẩn bị bản nộp này. |
| `tool/` | Mã nguồn, CSV nhóm, 24 test và 6 CSV lỗi mẫu; chạy độc lập bằng Python 3.12.6, 24/24 test đạt. Xem [hướng dẫn tool](tool/README.md). |
| `tool/evidence/` | 9 ảnh minh chứng CLO4 của TV5: CSV, kiểm tra đầu vào, sinh IOS, chạy hợp lệ/lỗi và 23 test gốc; xem [danh mục và đối chiếu với bản 24 test](tool/evidence/README.md). |
| `simulation/evidence/` | 8 ảnh TV1 về topology, VLAN/trunk, định tuyến, DHCP, tracert, Web và Email; xem [nội dung và giới hạn từng ảnh](simulation/evidence/README.md). Chưa xác minh liên hệ từng ảnh với phiên FINAL đang nộp. |
| `configs/server/` | 6 ảnh cấu hình thật có nguồn từ bản bàn giao TV4; đã xem nội dung và kiểm tra mã băm. Chưa xác minh chúng phản ánh mô hình FINAL. |
| `configs/routers/` | Đang trống: thiếu 2 bản running-config có căn cứ xuất từ FINAL. |
| `configs/switches/` | Đang trống: thiếu 7 bản running-config có căn cứ xuất từ FINAL. |
| `report/` | Đang trống: chưa có báo cáo tổng hợp cuối 20–35 trang, ưu tiên PDF. |

Các thư mục trống chỉ biểu thị vị trí cần bổ sung, không có tệp sản phẩm giả. Danh sách ứng viên không được chọn, ánh xạ nguồn → đích và bằng chứng kiểm thử nằm trong biên bản kiểm kê riêng bên ngoài thư mục nộp.

## Bố trí mạng và ảnh minh chứng

![Bố trí mạng khách sạn Nhóm 06](simulation/evidence/topology.png)

Ảnh do TV1 cung cấp minh họa bố trí thiết bị. Một số liên kết router trong ảnh màu đỏ; ảnh này chưa chứng minh trạng thái hoạt động đầy đủ của mô hình cuối. Các ảnh kiểm thử khác được mô tả riêng trong [danh mục minh chứng](simulation/evidence/README.md).

## Phạm vi repository và chạy công cụ

Repository hiện chứa toàn bộ sản phẩm thực có trong bộ `N06_Submission`, gồm mô hình, ảnh cấu hình Server, ảnh minh chứng và mã nguồn Python. Lịch sử các commit ban đầu của tool được giữ lại; mã nguồn hiện nằm trong `tool/`. Git không lưu thư mục trống, vì vậy các vị trí còn thiếu sản phẩm được liệt kê trong bảng trên để bổ sung sau.

Từ thư mục gốc repository, mở PowerShell và chạy:

```powershell
Set-Location -LiteralPath '.\tool'
python -X utf8 main.py hotel_vlans.csv
python -X utf8 -m unittest discover -s tests -v
```

Kết quả sinh vào `tool/outputs/` tính từ gốc repo và được Git bỏ qua. Hướng dẫn chi tiết về CSV, lệnh và giới hạn nằm trong [README của tool](tool/README.md).

## Mở mô hình

Dùng **Cisco Packet Tracer 9.0.1**, chọn File → Open → `simulation/N06_FINAL.pkt`. Nếu phiên đang mở có thay đổi chưa lưu, giữ nguyên phiên đó và dùng một phiên riêng để kiểm tra bản sao. Không ghi đè bài gốc.

Mã SHA-256 của bản sao đã đối chiếu:

```text
e91dab32c53ad88be956db0f573b9de7a388986afa4049a5aefc1a7cf9dbc0b9
```

Có thể kiểm tra lại từ thư mục này bằng PowerShell:

Bản nguồn FINAL thay đổi trong lúc chuẩn bị; bản trong thư mục này đã được cập nhật theo lần kiểm tra sau khi Packet Tracer đóng. Hash ở trên là hash của bản cập nhật, đã đối chiếu nguồn trước/sau sao chép và đích.

```powershell
Get-FileHash -LiteralPath '.\simulation\N06_FINAL.pkt' -Algorithm SHA256
```

Trong phiên chuẩn bị, máy có Packet Tracer 9.0.1.0858 và cửa sổ đang mở mang tên mô hình gốc FINAL. Việc đọc tiêu đề cửa sổ không xác nhận trạng thái đang chạy hoặc các thay đổi chưa lưu. Chưa thu được CLI từ cửa sổ thiết bị qua công cụ tự động; phiên chuẩn bị chỉ xác nhận sao chép tệp nguyên vẹn.

## Bổ sung cấu hình từ chính mô hình cuối

Trên từng thiết bị trong bản sao FINAL, mở CLI, vào privileged EXEC bằng `enable` nếu cần, rồi chạy `show running-config`. Có thể dùng `terminal length 0` nếu IOS của thiết bị hỗ trợ; nếu không, nhấn Space qua mọi trang và ghép đầy đủ output. Không nhập các tập lệnh của thành viên để thay cho việc xuất cấu hình.

Lưu văn bản thực tế, có hostname khớp thiết bị và đầy đủ đến dòng `end`, vào đúng các đường dẫn sau:

```text
configs/routers/N06-R-MAIN-running-config.txt
configs/routers/N06-R-REST-running-config.txt
configs/switches/N06-SW-CORE-running-config.txt
configs/switches/N06-SW-F1-running-config.txt
configs/switches/N06-SW-F2-running-config.txt
configs/switches/N06-SW-F3-running-config.txt
configs/switches/N06-SW-F4-running-config.txt
configs/switches/N06-SW-F5-running-config.txt
configs/switches/N06-SW-REST-running-config.txt
```

Đối chiếu từng tệp với output gốc: không còn `--More--`, không thiếu dòng tại chỗ nối trang, không lẫn nhiều hostname hoặc output kiểm thử. Ghi bằng chứng phiên mở đúng tệp FINAL vào biên bản kiểm kê ngoài bản nộp. Các bản running-config có thể chứa thông tin mô phỏng cần giữ trong bộ nộp riêng.

## Ảnh cấu hình Server

| Nhóm | Tệp hiện có | Nội dung đã đọc được |
|---|---|---|
| IP tĩnh | `01_Server_IP.png` | N06-SRV: Static, 10.6.2.18, mask 255.255.255.240, gateway 10.6.2.17, DNS 10.6.2.18. |
| DHCP | `04_DHCP_serverPool.png`, `09_DHCP_DanhSachCuoi.png` | DHCP On; kết hợp hai ảnh thấy 9 pool máy khách GUEST_F1–F5, RECEPTION, RESTAURANT, MANAGEMENT, CAMERA và thêm serverPool. Một số subnet mask trong bảng bị rút gọn. |
| DNS | `05_DNS.png` | DNS On; A record `mail.nhom06.local` và `www.nhom06.local` cùng trỏ 10.6.2.18. |
| EMAIL | `06_EMAIL_Server.png` | SMTP On, POP3 On, domain `nhom06.com`. |
| HTTP | `07_HTTP.png` | HTTP On, có `index.html` trong File Manager. |

Các ảnh trên là ảnh cấu hình, có tiêu đề N06-SRV; nguồn bàn giao mô tả chúng được chụp trước tích hợp. Vì vậy cả **5 nhóm ảnh đều còn chờ đối chiếu trên FINAL**.

Mở N06-SRV trong bản sao FINAL để đối chiếu Desktop → IP Configuration và Services → DHCP/DNS/HTTP/EMAIL. Nếu khác ảnh, chụp lại từ mô hình cuối; giữ tên tệp tương ứng trong `configs/server/` sau khi đã xác minh. Với DHCP, chọn từng pool để thấy rõ gateway, DNS, Start IP, mask, Max Users; lưu ảnh bổ sung dạng `configs/server/N06-SRV-DHCP-GUEST_F1.png` và tương tự cho từng pool còn lại. Chín dải máy khách cần được kiểm tra đủ; serverPool là pool bổ sung đang có trong bằng chứng TV4.

TV4 đã ghi nhận đổi domain Email từ `nhom06.local` sang `nhom06.com`; DNS/Web và tên máy chủ thư vẫn dùng `.local`. Đây là khác biệt quy ước cần xác nhận trên FINAL và thống nhất khi demo; không thay đồng loạt các tên miền. Không để lộ mật khẩu trong ảnh mới hoặc tài liệu công khai.
