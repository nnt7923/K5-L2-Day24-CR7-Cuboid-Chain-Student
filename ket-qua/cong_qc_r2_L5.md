# Cổng QC vòng 2 · L5 · lượt tác giả (HIEU)

Theo lab-24.md, T6: trước khi chuyển phần việc cho K1, chạy `checks.py` trên bản vừa lưu và ghi số cờ, cờ đã xử lý và lý do giữ lại.

| Mục | Giá trị |
| --- | --- |
| Bản xuất phát | `r1_L5_K2.csv` (66 hộp). Task 29 trên máy HIEU khớp tệp này trước lượt T (kiểm bằng `apply_L5.py --dry-run` trước khi xuất) |
| Bản sau lượt T | `r2_L5_T.csv` (66 hộp, tổng x 41,592) |
| `checks.py` | Bản trên main (9 luật) |
| Số cờ trước lượt T (`r1_L5_K2`) | 2 / 66 hộp (R_DAY 1, R_SPILL 1) |
| Số cờ sau lượt T (`r2_L5_T`) | 2 / 66 hộp (R_DAY 1, R_SPILL 1) |
| Cờ đã sửa ở lượt T | 0 |
| `prelabel.py cost r1_L5_K2 → r2_L5_T` | giữ 66, sửa 0, xóa 0, thêm 0 |

## Thay đổi ở lượt T

Không có. ĐX-01, ĐX-02, ĐX-03 trong `cr_form.csv` còn `cho_duyet` nên vòng 2 vẫn áp câu của v0. Trước khi lưu đã soát lại theo hành động trong `chi_so_vong2_HIEU.md`: quét cụm điểm nhỏ đứng thẳng (người đi bộ, xe máy) và cụm cỡ xe ở 25–50 m chưa có hộp trên cả 6 frame, đối chiếu camera; không còn vật thiếu ngoài 3 hộp K1 vòng 1 đã thêm (3421, 3422, 3423). 14 cụm cỡ xe ở xa đều là tường rào công trình (s04f51), bụi cây, hàng rào, tán cây hoặc nhà chờ. Claude soát, HIEU xuất snapshot.

## Cờ giữ lại

| Frame | Hộp | Cờ | Lý do giữ lại |
| --- | --- | --- | --- |
| s01f16 | 3323 | E2 (R_DAY) | Xe trắng đỗ cách 49,8 m sau hàng cây, chỉ 9 điểm; cam06 thấy xe đúng chỗ hộp. Vòng điểm quanh hộp lẫn ngọn cây nên mặt nền script lấy sai; đã ghi chờ phân xử từ vòng 1 |
| s01f16 | 3327 | E7 (R_SPILL) | cam06 thấy rõ xe trắng sau hàng rào cây đỏ, hộp ôm đúng thân xe (118 điểm); điểm tràn trong vành 0,5 m là lá bụi cây sát xe; cờ nhầm |

## Chờ phân xử, nhờ K1 vòng 2 (PHUC) xem camera

| Frame | Hộp | Vấn đề |
| --- | --- | --- |
| s05f09 | (chưa có hộp) | Nhóm người cùng xe máy đứng ven đường ở (−35,2; −24,2), cách 42,7 m, 89 điểm dính hàng rào, không tách được từng xe. Guideline v1 ghi là ca chưa có quy tắc gán, giữ theo v0 |
| s01f16 / s05f09 | n2 (Bus), g3 (Truck), 3324 | Chiều dài ước lượng vì LiDAR chỉ thấy một đầu xe (11,0 m; 8,5 m; 4,6 m) |
| s02f19 / s05f09 | 3421, 3422, 3423 | Hướng đi của người đi bộ để 270°, camera chưa đủ rõ |
