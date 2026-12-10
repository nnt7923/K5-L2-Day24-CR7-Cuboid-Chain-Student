# Cổng QC vòng 2 · L1 · lượt tác giả (TRUONG)

Theo lab-24.md, T6: trước khi chuyển phần việc cho K1, chạy `checks.py` trên bản vừa lưu và ghi số cờ, cờ đã xử lý và lý do giữ lại.

| Mục | Giá trị |
| --- | --- |
| Bản xuất phát | `r1_L1_K2.csv` (95 hộp). Task 38 trên máy TRUONG khớp tệp này trước khi sửa (95 hộp, tổng x khớp) |
| Bản sau lượt T | `r2_L1_T.csv` (95 hộp) |
| `checks.py` | Bản trên main (9 luật) |
| Số cờ trước lượt T (`r1_L1_K2`) | 11 / 95 hộp |
| Số cờ sau lượt T (`r2_L1_T`) | 10 / 95 hộp (R_SPILL 4, R_AXIS 3, R_CLASS 3) |
| Cờ đã sửa ở lượt T | 1 (4779 R_SIZE) |
| `prelabel.py cost r1_L1_K2 → r2_L1_T` | giữ 90, sửa 5, xóa 0, thêm 0 |

## Thay đổi ở lượt T

| Frame | Hộp | Thay đổi | Căn cứ |
| --- | --- | --- | --- |
| s01f49 | 4709 | Xoay 180° (yaw 89° → 269°) | Camera trước thấy đuôi xe (đèn hậu); các xe cùng làn yaw ≈ 270° |
| s01f49 | 4718 | Xoay 180° (yaw 91° → 271°) | Camera trước thấy đuôi xe trắng, đèn hậu |
| s02f08 | 4735 | Xoay 180° (yaw 86° → 266°) | Camera trước thấy đuôi xe đen; cùng chiều xe 4722 (yaw 270°) |
| s03f28 | 4746 | Xoay 180° (yaw 84° → 264°) | Camera trước thấy đuôi xe đen phía trước |
| s05f47 | 4779 | w 3,08 → 1,85 m; h 2,31 → 2,05 m; dời ngang 0,44 m vào cụm điểm | Cụm điểm rộng 1,74 m, cao 2,04 m; camera là xe van (R-CR7-5: Car vì cao ≤ 2,1 m, dài 4,74 m) |

Cách soi: chiếu mọi xe ≤ 40 m của L1 lên ảnh camera (mặt đầu hộp tô màu) và so với hướng xe cùng làn; kiểm cụm điểm LiDAR cho hộp có cờ. Công cụ: `local/xem_hop.py` (Claude chạy, TRUONG xác nhận).

## Cờ giữ lại

| Frame | Hộp | Cờ | Lý do giữ lại |
| --- | --- | --- | --- |
| s01f03 | 4697 | E1 (R_AXIS) | Cụm điểm dạng chữ L (chỉ thấy một góc xe), trục PCA lệch nhưng hướng hiện tại chứa nhiều điểm nhất; cờ nhầm |
| s01f49 | 4709, 4710 | E1 (R_AXIS) | Cùng hướng với các xe trong làn (≈ 270°), camera thấy đuôi xe; cờ nhầm do cụm điểm chữ L |
| s02f08 | 4731 | E4 (R_CLASS) | Cụm điểm cao 2,38 m gồm cả người đi xe đạp đứng cạnh; xe trên camera là sedan, giữ Car |
| s03f28 | 4748, 4751, 4752 | E7, E4 | Hộp nằm sau hàng cây / nhà chờ xe buýt, điểm tràn là cây và mái nhà chờ; cần K1 xem camera, chưa đủ căn cứ sửa |
| s04f46 | 4762 | E7 (R_SPILL) | Xe đỏ sát xe trắng bên cạnh, điểm tràn thuộc xe kia |
| s05f47 | 4768 | E4 (R_CLASS) | Cụm điểm cao 2,0 m gồm cả hàng cây phía sau; giữ Car |
| s05f47 | 4769 | E7 (R_SPILL) | Cách 44 m, 19 điểm, mặt nền không chắc; chờ K1 xem camera |

Người kiểm K1 vòng 2 (PHU) xem trước: hướng của **4690** (Truck, s01f03; yaw ngược hàng xe chờ ở giao lộ), các hộp sau hàng cây ở s03f28 (4745, 4747, 4748, 4751, 4752) và 4769. Khi ghi `audit_log_r2.csv`, đặt `co_bi_script_co = co` cho lỗi trùng hộp ở bảng trên.
