# Cổng QC vòng 2 · L3 · lượt tác giả (PHU)

Theo lab-24.md, T6: trước khi chuyển phần việc cho K1, chạy `checks.py` trên bản vừa lưu và ghi số cờ, cờ đã xử lý và lý do giữ lại.

| Mục | Giá trị |
| --- | --- |
| Bản xuất phát | `r1_L3_K2.csv` (62 hộp). Task 37 trên máy PHU khớp từng byte với tệp này trước khi sửa |
| Bản sau lượt T | `r2_L3_T.csv` (62 hộp) |
| `checks.py` | Bản trên main sau commit `d82abcf` (có `rule_class`, `rule_day` mới) |
| Số cờ trên `r2_L3_T` | 5 cờ / 62 hộp (R_CLASS 3, R_DAY 2) |
| Cờ đã sửa ở lượt T | 0 |
| Cờ giữ lại | 5, lý do ở bảng dưới (cả 5 cần ảnh camera, LiDAR không đủ để kết luận) |
| `prelabel.py cost r1_L3_K2 → r2_L3_T` | giữ 62, sửa 0, xóa 0, thêm 0 |

| Frame | Hộp | Lớp | Cờ | Số đo LiDAR | Lý do giữ lại |
| --- | --- | --- | --- | --- | --- |
| s02f31 | 4749 | Car | E4 (R_CLASS) | Cụm 188 điểm, dài 1,15 m, cao 2,48 m; hộp 3,70 × 1,62 × 1,41 m | Cụm điểm hẹp và cao, giống cột hoặc thân cây hơn là xe tải. Cần camera để chọn giữa xóa hộp ma (R-CR7-2) và đổi lớp. Chờ phân xử |
| s03f06 | 4836 | Car | E4 (R_CLASS) | Cụm 406 điểm, dài 3,69 m, cao 2,16 m; hộp cao 2,24 m | Cao hơn ngưỡng Car 2,1 m theo R-CR7-5. Cần camera để phân biệt van có giá nóc với Truck. Đã ghi E4 chờ phân xử ở vòng 1 |
| s03f06 | 4837 | Truck | E4 (R_CLASS) | Cụm 208 điểm, dài 2,73 m, cao 1,83 m; hộp 3,08 × 1,59 × 1,99 m | Kích thước giống Car. Cần camera để xem có thùng hàng tách cabin không. Đã ghi E4 chờ phân xử ở vòng 1 |
| s03f54 | 4783 | Car | E2 (R_DAY) | 119 điểm trong hộp, chỉ nằm từ −0,91 đến −0,49 m; cụm cao 0,44 m; mặt đường ước lượng −0,93 m, đáy hộp −1,82 m | Hoặc đáy chìm 0,9 m, hoặc đây không phải xe (vật thấp 0,44 m). Hạ hay nâng hộp đều có thể sai. Cần camera |
| s03f54 | 4787 | Car | E2 (R_DAY) | 22 điểm trong hộp, cách 24 m; mặt đường ước lượng −1,45 m, đáy −2,18 m | Ít điểm, ước lượng mặt đường thiếu tin cậy (quanh hộp chỉ khoảng 5 điểm nền ở bán kính 3 m). Cần camera |

Người kiểm K1 vòng 2 (HIEU) xem 5 hộp này trên camera trước tiên. Khi ghi `audit_log_r2.csv`, đặt `co_bi_script_co = co` cho các lỗi trùng hộp ở bảng trên.
