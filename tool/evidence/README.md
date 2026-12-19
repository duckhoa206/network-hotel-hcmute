# Minh chứng CLO4 — Thành viên 5

Chín ảnh gốc do TV5 cung cấp, được sao chép nguyên vẹn và đối chiếu SHA-256 với thư mục nguồn. Ảnh minh họa dữ liệu, mã nguồn và kết quả chạy công cụ sinh lệnh VLAN/access.

| Ảnh | Nội dung |
|---|---|
| [01 — Cấu trúc và môi trường](TV05_CLO4_01_cau_truc.png) | Thư mục làm việc ban đầu và Python 3.12.10. |
| [02 — CSV](TV05_CLO4_02_csv.png) | Header và dữ liệu quy hoạch switch/VLAN/cổng. |
| [03A — Kiểm tra VLAN](TV05_CLO4_03A_kiem_tra_vlan.png) | Kiểm tra switch, VLAN ID, tên VLAN và dòng khai báo VLAN. |
| [03B — Kiểm tra cổng](TV05_CLO4_03B_kiem_tra_cong.png) | Kiểm tra trùng cổng, loại cổng trunk và quy hoạch access. |
| [04 — Sinh lệnh IOS](TV05_CLO4_04_sinh_ios.png) | Sinh khối VLAN và cấu hình interface access. |
| [05 — Chạy hợp lệ](TV05_CLO4_05_chay_hop_le.png) | 56 dòng, 7 switch, 55 khối VLAN, 11 khối access; mã thoát 0. |
| [06 — Đầu ra REST](TV05_CLO4_06_outputs_rest.png) | VLAN 60 RESTAURANT, Fa0/1 và Gi0/1 ở chế độ access. |
| [07 — CSV lỗi](TV05_CLO4_07_csv_loi.png) | Từ chối VLAN 4095 tại dòng 2, mã thoát 1, không tạo outputs-invalid. |
| [08 — Unittest gốc](TV05_CLO4_08_unittest.png) | 23/23 test đạt trong 19.914 giây, mã thoát 0. |

## Đối chiếu với bản nộp hiện tại

Ảnh ghi lại lần chạy của TV5 bằng **Python 3.12.10**, với **23 test gốc**. Bản đóng gói hiện tại đã được kiểm tra riêng bằng **Python 3.12.6**, đạt **24/24 test** sau khi bổ sung một ca kiểm tra cùng cổng trên cùng switch bị gán hai VLAN khác nhau. Ảnh 08 không phải ảnh của lần chạy 24 test.

Đường dẫn trong ảnh thuộc thư mục làm việc ban đầu của TV5. Để chạy bản nộp, làm theo [hướng dẫn hiện tại](../README.md); mã nguồn đối chiếu là [main.py](../main.py). Ảnh mã nguồn chỉ minh họa một phần chương trình.

Các ảnh này chứng minh thao tác và kết quả của công cụ Python ở lần chụp; không xác nhận cấu hình thiết bị hoặc kết nối trong mô hình Packet Tracer FINAL.
