# Cổng QC vòng 2 · L2 · lượt tác giả (PHUC)

Theo lab-24.md, T6: trước khi chuyển phần việc cho K1, chạy `checks.py` trên bản vừa lưu và ghi số cờ, cờ đã xử lý và lý do giữ lại.

| Mục | Giá trị |
| --- | --- |
| Bản xuất phát | `r1_L2_K2.csv` (58 hộp). Task 37 trên máy PHUC khớp tệp này trước khi sửa |
| Bản sau lượt T | `r2_L2_T.csv` (58 hộp) |
| `checks.py` | Bản trên main (9 luật) |
| Số cờ trước lượt T (`r1_L2_K2`) | 7 cờ / 6 hộp |
| Số cờ sau lượt T (`r2_L2_T`) | 6 cờ / 58 hộp (R_DAY 3, R_CLASS 3) |
| Cờ đã sửa ở lượt T | 1 (5855 R_DAY) |
| `prelabel.py cost r1_L2_K2 → r2_L2_T` | giữ 57, sửa 1, xóa 0, thêm 0 |

## Thay đổi ở lượt T

| Frame | Hộp | Thay đổi | Căn cứ |
| --- | --- | --- | --- |
| s03f12 | 5855 (Truck) | z −0,81 → −1,06; h 1,60 → 1,86 m (đáy hạ xuống mặt đường −1,99 m, đỉnh −0,13 m) | Đáy cao hơn mặt đường 0,39 m (330 điểm trong hộp, cách 18 m); camera cam03 thấy bánh xe nằm thấp hơn đáy hộp. Sau khi hạ đáy, kiểm lại đỉnh theo cụm điểm cao 1,86 m (đề xuất ĐX-01) |

## Cờ giữ lại

| Frame | Hộp | Cờ | Lý do giữ lại |
| --- | --- | --- | --- |
| s03f12 | 5855 | E4 (R_CLASS) | Cờ nhầm: camera thấy xe tải nhỏ có thùng hàng tách cabin, Truck đúng theo R-CR7-5 |
| s05f38 | 5858 | E4 (R_CLASS) | Xe van xanh chở hàng, hộp cao 2,16 m vượt ngưỡng 2,1 m chưa đến 3% (trong dung sai 15%); giữ Car |
| s03f12 | 5821 | E4 (R_CLASS) | Cam05 bị thân xe lớn ở gần che, không đối chiếu được; cần K1 xem lại |
| s01f39 | 5781 | E6 (R_DAY) | Hộp Cyclist nằm trên hàng cây (41 điểm, cao 1,6 m); người đi xe ở sát cạnh hộp (lệch khoảng 1,3 m), chưa đủ căn cứ xóa (R-CR7-2). Chờ phân xử |
| s03f12 | 5819, 5822 | E2 (R_DAY) | Đám đông ở vạch qua đường, ước lượng mặt đường không chắc (gap 0,39 và 0,33 m). Chờ phân xử |

Không có cờ nhưng K1 nên soát: 5857 (Bus s05f38, dài 17 m). LiDAR chỉ thấy mặt đuôi xe buýt nên không kiểm được chiều dài; 17 m vẫn trong khoảng Bus của Bảng 4.3.

Người kiểm K1 vòng 2 (LONG) xem 6 hộp trên trước. Khi ghi `audit_log_r2.csv`, đặt `co_bi_script_co = co` cho lỗi trùng hộp ở bảng trên.
