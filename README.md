<div align="center">

# THIẾT KẾ VÀ TRIỂN KHAI HỆ THỐNG MẠNG CHO KHÁCH SẠN 5 TẦNG

**Nhóm 06 · Đề tài 06 · Mạng máy tính căn bản**

![Packet Tracer](https://img.shields.io/badge/Cisco_Packet_Tracer-9.0.1-049FD9?logo=cisco&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)

[**Báo cáo PDF**](report/N06%20-%20BÁO%20CÁO%20BÀI%20TẬP%20LỚN.pdf) · [**Mô hình Packet Tracer**](simulation/N06_FINAL.pkt) · [**Video demo**](https://drive.google.com/drive/folders/1l2Q387QROmzp0sUdVUFfaHnpxLQZRSmi) · [**Slide**](https://www.canva.com/design/DAHeLCMsang/KnBmrN7wWL-7UklQB93uZQ/edit)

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

![Sơ đồ mạng khách sạn Nhóm 06](evidence/topology.png)

Xem [ảnh cấu hình và kết quả kiểm thử](evidence/README.md) để tra cứu theo thiết bị và dịch vụ.

## Cấu trúc repository

```text
.
├── README.md
├── simulation/
│   └── N06_FINAL.pkt       # Mô hình mạng nộp bài
├── configs/
│   ├── routers/           # 2 bản running-config router
│   ├── switches/          # 7 bản running-config switch
│   └── server/            # 01_IP, 02_DHCP, 03_DNS, 04_HTTP, 05_EMAIL
├── evidence/              # Topology và ảnh minh chứng theo nhóm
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

**Cấu hình thiết bị:** xem [configs/](configs/README.md), gồm 2 bản running-config router, 7 bản running-config switch và 5 ảnh cấu hình Server. Các tệp lệnh do tool sinh được lưu riêng trong `tool/outputs/`.

**Tài liệu:** báo cáo tổng hợp có 35 trang PDF; bản Word nằm trong `report/`. Slide Canva gồm 17 trang; video trên Google Drive dài 5 phút 35 giây. Hai liên kết được tách riêng ở đầu trang và trong [tệp liên kết](report/video_demo+slides.txt).

**Kết quả CLO4:** bản hiện tại đạt 24/24 test, gồm 23 test gốc và một test bổ sung về xung đột VLAN trên cùng cổng. Các ảnh, báo cáo và slide ghi 23/23 là kết quả của bộ test gốc; xem [ghi chú minh chứng](tool/evidence/README.md).

**Đối chiếu trước khi nộp:** cần mở chính `simulation/N06_FINAL.pkt` trong Packet Tracer 9.0.1, đối chiếu 9 bản running-config và ảnh Server với mô hình này. Ảnh DHCP cho thấy đủ 10 pool, nhưng chưa đọc rõ toàn bộ subnet mask của 9 pool không được chọn. Cần kiểm tra các mask đó trong mô hình, quyền xem slide bằng phiên không đăng nhập và nội dung/âm thanh toàn bộ video.
