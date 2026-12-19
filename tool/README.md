# Công cụ sinh cấu hình VLAN — Nhóm 06

Đọc `hotel_vlans.csv`, kiểm tra switch/VLAN/cổng và sinh lệnh Cisco IOS cho 7 switch. Dùng **Python 3.12**, không cần cài thư viện ngoài.

Từ thư mục gốc repository, chạy trong PowerShell (nếu giải nén riêng `tool.zip`, mở PowerShell tại thư mục chứa `tool/`):

```powershell
cd tool
python -X utf8 main.py hotel_vlans.csv
python -X utf8 -m unittest discover -s tests -v
```

- Kết quả nằm trong `tool/outputs/`: 7 tệp `.txt`, tương ứng 7 switch.
- CSV có 4 cột: `switch,vlan_id,vlan_name,port`; để trống `port` nếu chỉ khai báo VLAN.
- Dữ liệu nhóm: **56 dòng → 55 khối VLAN và 11 khối access**. Bộ kiểm thử hiện tại: **24/24 đạt**.
- Công cụ chỉ sinh VLAN và access; cấu hình trunk, định tuyến và dịch vụ thực hiện trong Packet Tracer.

Kiểm tra CSV sai (VLAN 4095 phải bị từ chối, mã thoát 1):

```powershell
python -X utf8 main.py tests/data/invalid_vlan.csv --output-dir outputs-invalid
```

Tùy chọn thư mục đầu ra:

```powershell
python -X utf8 main.py hotel_vlans.csv --output-dir outputs-demo
```

Xem [ảnh minh chứng TV5](evidence/README.md). Ảnh unittest gốc ghi 23 test; bản hiện tại có thêm một ca kiểm tra trùng cổng.
