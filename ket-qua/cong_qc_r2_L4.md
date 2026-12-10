# Cổng QC vòng 2 · L4 · lượt tác giả (LONG)

Theo lab-24.md, T6: trước khi chuyển phần việc cho K1, chạy `checks.py` trên bản vừa lưu và ghi số cờ, cờ đã xử lý và lý do giữ lại.

| Mục | Giá trị |
| --- | --- |
| Bản xuất phát | `r1_L4_K2.csv` (83 hộp). Task 25 trên máy LONG khớp tệp này trước khi sửa (83 hộp, tổng x 337,679 khớp) |
| Bản sau lượt T | `r2_L4_T.csv` (83 hộp) |
| `checks.py` | Bản trên main (9 luật) |
| Số cờ trước lượt T (`r1_L4_K2`) | 4 / 83 hộp (R_DAY 2, R_SIZE 1, R_SPILL 1) |
| Số cờ sau lượt T (`r2_L4_T`) | 3 / 83 hộp (R_DAY 2, R_SPILL 1) |
| Cờ đã sửa ở lượt T | 1 (4897 R_SIZE) |
| `prelabel.py cost r1_L4_K2 → r2_L4_T` | giữ 80, sửa 3, xóa 0, thêm 0 |

## Thay đổi ở lượt T

| Frame | Hộp | Thay đổi | Căn cứ |
| --- | --- | --- | --- |
| s04f06 | 4944 | Xoay 180° (yaw 89° → 269°) | Camera sau (cam09) thấy kính lái và biển số trước của xe van: xe chạy theo sau ego; các xe cùng làn 4936, 4937 yaw 260°–266° (R-CR7-3) |
| s01f23 | 4892 | Xoay 180° (yaw 92° → 272°) | Camera sau (cam09) thấy đèn pha và lưới tản nhiệt; cùng chiều xe 4885 (yaw 271°) (R-CR7-3) |
| s01f23 | 4897 | l 1,34 → 1,80 m | Cyclist bị xe trắng che (occluded = 1), LiDAR chỉ thấy 0,9 m; vẽ đủ kích thước thật theo R-CR7-1, Bảng 4.3 Cyclist dài 1,6–3,5 m |

Cách soi: chiếu 53 xe ≤ 40 m của L4 lên ảnh camera (tô mặt đầu hộp), tính đầu hay đuôi hộp gần camera hơn, rồi so với việc camera thấy đèn pha hay đèn hậu. cam01 là camera trước, cam09 là camera sau (xác nhận bằng cặp 4904 / 4906 ở s02f26: cùng yaw ≈ 270°, cam01 thấy đuôi, cam09 thấy đầu). Hộp 4886 (s01f23) nghi ngược đầu ở ảnh nhỏ, ảnh lớn thấy đèn hậu ở đúng phía đuôi hộp nên giữ nguyên. Claude chạy, LONG xác nhận.

## Cờ giữ lại

| Frame | Hộp | Cờ | Lý do giữ lại |
| --- | --- | --- | --- |
| s05f17 | 4995 | E2 (R_DAY) | Xe ở làn bên kia, sau hàng rào cây; mặt nền script lấy là ngọn bụi cây (cao hơn đường khoảng 0,7 m). Đỉnh cụm điểm khớp xe cao 1,4 m; cờ nhầm |
| s01f23 | 4894 | E2 (R_DAY) | Xe bị xe trắng che, vòng điểm quanh hộp lẫn thân xe trắng nên mặt nền sai; đáy hộp cùng mức các xe lân cận; cờ nhầm |
| s01f23 | 4997 | E7 (R_SPILL) | Xe cách 32,8 m bị xe trắng che, chỉ có khoảng 12 điểm; điểm tràn thuộc vật bên cạnh; giữ theo vị trí đã khôi phục ở vòng 1 |

## Chờ phân xử, nhờ K1 vòng 2 (TRUONG) xem camera

| Frame | Hộp | Vấn đề |
| --- | --- | --- |
| s01f23 | 4890 | Car cách 35,6 m, yaw ≈ 0° (cắt ngang dòng xe), 64 điểm, cao 1,4 m. Trên cam01 hộp nằm đúng chỗ nhóm người đi bộ và xe máy qua vạch; có thể là xe phía sau nhóm người hoặc hộp đè lên người (E4/E6). Chưa đủ căn cứ sửa |
