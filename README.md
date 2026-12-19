<div align="center">

# THIẾT KẾ VÀ TRIỂN KHAI HỆ THỐNG MẠNG CHO KHÁCH SẠN 5 TẦNG

**Nhóm 06 · Đề tài 06 · Mạng máy tính căn bản**

![Packet Tracer](https://img.shields.io/badge/Cisco_Packet_Tracer-9.0.1-049FD9?logo=cisco&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Trạng thái](https://img.shields.io/badge/Trạng_thái-Hoàn_thành-2ea44f)

[**Báo cáo PDF**](report/N06%20-%20BÁO%20CÁO%20BÀI%20TẬP%20LỚN.pdf) · [**Mô hình Packet Tracer**](simulation/N06_FINAL.pkt) · [**Video demo & Slide**](https://drive.google.com/drive/u/5/folders/1l2Q387QROmzp0sUdVUFfaHnpxLQZRSmi) · [**Ảnh minh chứng**](configs/README.md)

</div>

---

## Thông tin học phần

**Trường Đại học Công nghệ Kỹ thuật TP. Hồ Chí Minh — Khoa Công nghệ Thông tin**<br>
Học kỳ I, năm học **2026–2027** · Lớp học phần **261NEES330380_06**<br>
Giảng viên hướng dẫn: **ThS. Đỗ Minh Hậu**

## Thành viên và phân công

| TV | Họ và tên | MSSV | Phạm vi phụ trách |
|:---:|---|:---:|---|
| 1 | **Huỳnh Trung Nghĩa** | `24133903` | Thiết kế sơ đồ, quy hoạch IPv4/IPv6, tích hợp hệ thống, nghiệm thu và tổng hợp báo cáo. |
| 2 | **Nguyễn Thị Trúc Mai** | `24110284` | Cấu hình VLAN, cổng access, trunk, STP và kiểm thử chuyển mạch. |
| 3 | **Phạm Đức Khoa** | `24149170` | Định tuyến liên VLAN, định tuyến giữa hai khu vực và chuyển tiếp DHCP. |
| 4 | **Châu Kim Huy** | `24162040` | Cấu hình máy chủ, DHCP, DNS, HTTP, Email và kiểm dịch vụ trên máy khách. |
| 5 | **Đỗ Quốc Vinh** | `24110383` | Phát triển công cụ sinh cấu hình VLAN từ CSV, kiểm tra dữ liệu đầu vào và chương trình. |

## Tổng quan đề tài

Xây dựng mô hình mạng khách sạn 5 tầng và khu nhà hàng bằng Cisco Packet Tracer. Hệ thống phân chia VLAN theo khu vực/chức năng, kết nối qua 2 router và 7 switch, cung cấp các dịch vụ mạng tập trung trên Server.

**Trạng thái: đã hoàn thành các hạng mục của đề tài theo bản bàn giao của nhóm**, gồm thiết kế, cấu hình, kiểm thử, công cụ Python, báo cáo, slide và video demo.

| Hạng mục | Nội dung |
|---|---|
| Thiết kế | Sơ đồ mạng, quy hoạch địa chỉ IPv4/IPv6 và phân chia VLAN. |
| Chuyển mạch | VLAN, access, trunk và STP. |
| Định tuyến | Liên VLAN, kết nối tòa chính với nhà hàng và DHCP relay. |
| Dịch vụ | DHCP, DNS, HTTP và Email. |
| Kiểm thử | Cấp phát IP, ping, traceroute, truy cập Web và nhận Email. |
| Công cụ CLO4 | Sinh lệnh VLAN/access từ CSV; bộ kiểm thử Python đạt 24/24. |
| Tài liệu | Báo cáo Word/PDF, slide, video demo và ảnh minh chứng. |

## Sơ đồ hệ thống

![Sơ đồ mạng khách sạn Nhóm 06](configs/topology.png)

Xem [ảnh cấu hình và kết quả kiểm thử](configs/README.md) để tra cứu theo thiết bị và dịch vụ.

## Cấu trúc repository

```text
.
├── README.md
├── simulation/
│   └── N06_FINAL.pkt       # Mô hình mạng hoàn chỉnh
├── configs/
│   ├── topology.png       # Sơ đồ toàn mạng
│   ├── switches/          # VLAN và trunk
│   ├── routers/           # Định tuyến và ping
│   ├── server/            # IP và các dịch vụ Server
│   ├── clients/           # DHCP, tracert, Web, Email
│   └── tool/              # Ảnh kết quả sinh cấu hình
├── tool/
│   ├── main.py            # Chương trình Python
│   ├── hotel_vlans.csv    # Dữ liệu quy hoạch VLAN
│   ├── tests/             # Bộ kiểm thử và CSV lỗi mẫu
│   └── evidence/          # Minh chứng CLO4 của TV5
└── report/                # Báo cáo Word/PDF và liên kết demo, slide
```

## Hướng dẫn sử dụng

**Mô phỏng:** mở [N06_FINAL.pkt](simulation/N06_FINAL.pkt) bằng **Cisco Packet Tracer 9.0.1**. Tên miền Web: `www.nhom06.local`; Email dùng miền `nhom06.com`.

**Công cụ Python:** từ thư mục gốc repository, mở PowerShell:

```powershell
cd tool
python -X utf8 main.py hotel_vlans.csv
python -X utf8 -m unittest discover -s tests -v
```

Lệnh đầu sinh 7 tệp cấu hình vào `tool/outputs/`; lệnh sau chạy bộ kiểm thử. Không cần cài thư viện ngoài. Xem [hướng dẫn tool](tool/README.md) và [minh chứng TV5](tool/evidence/README.md).

**Tài liệu:** đọc báo cáo PDF qua liên kết đầu trang; bản Word nằm trong `report/`. Slide và video demo được lưu trên Google Drive của nhóm.
