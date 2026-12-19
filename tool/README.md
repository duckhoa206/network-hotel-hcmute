# Công cụ sinh lệnh VLAN và cổng access — Nhóm 06, Đề 6

Công cụ đọc CSV UTF-8, kiểm tra danh mục switch/VLAN/cổng của mạng khách sạn 5 tầng và sinh lệnh Cisco IOS cho từng switch. Chương trình chạy offline, chỉ dùng thư viện chuẩn Python; không cần cài gói ngoài.

## Môi trường đã thử

Đã chạy độc lập trên Windows bằng **Python 3.12.6**. Mở PowerShell tại thư mục gốc của repo, nơi có `main.py` và `hotel_vlans.csv`. Tất cả dữ liệu cần thiết nằm trong repo này.

```powershell
python --version
python -X utf8 main.py hotel_vlans.csv
```

Đây là các lệnh đã chạy thật trong bản thử sạch. Lệnh thứ hai trả mã thoát 0 và in:

```text
56 dòng dữ liệu, 7 switch, 55 khối VLAN, 11 khối access.
```

## Dữ liệu CSV

Tệp dùng UTF-8 không BOM, header đúng thứ tự và đúng chữ thường:

```csv
switch,vlan_id,vlan_name,port
N06-SW-CORE,10,GUEST_F1,
N06-SW-CORE,90,SERVER,Fa0/6
```

Hai dòng mẫu trên lấy nguyên từ CSV nhóm. Đây chỉ là phần trích; hãy dùng toàn bộ `hotel_vlans.csv` khi chạy vì chương trình kiểm tra đủ switch, VLAN và cổng bắt buộc.

| Cột | Ý nghĩa |
|---|---|
| `switch` | Hostname đúng trong danh mục: CORE, F1–F5, REST với tiền tố `N06-SW-`. |
| `vlan_id` | Số nguyên 1–4094, đồng thời phải thuộc danh mục VLAN của switch đó. |
| `vlan_name` | Tên VLAN chính xác theo bảng quy hoạch được mã hóa trong chương trình. |
| `port` | Cổng access được quy hoạch trên switch, hoặc để trống cho dòng chỉ tạo VLAN. |

Tòa chính dùng VLAN 10, 20, 30, 40, 50, 55, 70, 80, 90; REST dùng VLAN 60. Hai cổng REST cùng VLAN 60 nên 56 dòng dữ liệu tạo 55 khối VLAN. Cùng tên cổng trên hai switch khác nhau được xét riêng.

## Đầu ra

Mặc định, thư mục `outputs/` được tạo cạnh `main.py`, chứa đúng bảy tệp:

```text
N06-SW-CORE.txt
N06-SW-F1.txt
N06-SW-F2.txt
N06-SW-F3.txt
N06-SW-F4.txt
N06-SW-F5.txt
N06-SW-REST.txt
```

Ví dụ toàn bộ kết quả của REST:

```text
enable
configure terminal
vlan 60
 name RESTAURANT
exit
interface Fa0/1
 switchport mode access
 switchport access vlan 60
exit
interface Gi0/1
 switchport mode access
 switchport access vlan 60
exit
end
```

Có thể chọn thư mục đầu ra khác. Đường dẫn tương đối được tính từ thư mục PowerShell đang đứng:

```powershell
python -X utf8 main.py hotel_vlans.csv --output-dir outputs-demo
```

Lệnh này đã chạy và trả mã 0. Các tệp sinh ra có cùng nội dung với lần chạy mặc định. Đầu ra có thể sinh lại và được `.gitignore` bỏ qua; repo không cần chứa sẵn chúng. Các test tự tạo kết quả mong đợi, không phụ thuộc ảnh, báo cáo hay bản kết quả bên ngoài.

## Kiểm thử

```powershell
python -X utf8 -m unittest discover -s tests -v
```

Kết quả đã chạy trong bản sao độc lập: **24/24 test đạt**, mã thoát 0. Bộ test gồm 23 ca có sẵn và một ca bổ sung cho cùng cổng trên cùng switch bị gán hai VLAN khác nhau. Các giá trị kỳ vọng của bộ test gốc được giữ nguyên.

Hai lệnh kiểm tra dữ liệu lỗi dưới đây cũng đã chạy thật và **phải trả mã 1**:

```powershell
python -X utf8 main.py tests/data/invalid_vlan.csv --output-dir outputs-invalid
python -X utf8 main.py tests/data/conflicting_port.csv --output-dir outputs-conflict
```

Thông báo tương ứng:

```text
Lỗi: Dòng 2: VLAN ID '4095' ngoài khoảng 1–4094.
Lỗi: Dòng 3: N06-SW-CORE Fa0/7 bị trùng cổng access.
```

Hai ca lỗi không tạo thư mục đầu ra mới. Chương trình kiểm tra đầu vào trước khi ghi; bộ test còn kiểm tra giữ nguyên đầu ra đã có khi CSV sai và hoàn tác khi thay tệp bị lỗi.

## Ảnh minh chứng của TV5

Xem [9 ảnh và mô tả từng ảnh](evidence/README.md), gồm dữ liệu CSV, kiểm tra VLAN/cổng, sinh IOS, đầu ra REST và các lần chạy hợp lệ/lỗi. Ảnh unittest ghi lại **23 test gốc trên Python 3.12.10**; kết quả **24/24 trên Python 3.12.6** nêu ở trên là lần kiểm tra riêng của bản đóng gói sau khi bổ sung một ca kiểm tra trùng cổng.

## Phạm vi và giới hạn

- Danh mục switch, tên VLAN và cổng access cố định theo dữ liệu Nhóm 06. CSV đúng cú pháp nhưng thiếu thành phần bắt buộc hoặc khác quy hoạch vẫn bị từ chối.
- Chương trình chỉ sinh lệnh tạo VLAN và gán access, không sinh trunk, STP, định tuyến hoặc dịch vụ Server. Chương trình không kết nối thiết bị và không tự nhập lệnh vào Packet Tracer.
- Các tệp đầu ra là tập lệnh đầu vào, không phải bản xuất `show running-config` và không chứng minh mô hình cuối đã được cấu hình đúng.
- Các tệp đích cùng tên có thể được thay thế khi chạy hợp lệ. Cơ chế hoàn tác không bảo đảm xử lý mất điện, dừng tiến trình, ghi đồng thời hoặc lỗi ngay trong quá trình hoàn tác.
- Kiểm thử Python xác nhận hành vi trong phạm vi các ca đã chạy. Cấu hình thực tế và kết nối mạng cần kiểm tra riêng trong Cisco Packet Tracer 9.0.1.
