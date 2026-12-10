# Lượt K1 vòng 2 · L5 · PHUC (máy PHUC, task 39)

| Mục | Giá trị |
| --- | --- |
| Bản kiểm | `r2_L5_T.csv` (HIEU, 66 hộp). Task 39 trên máy PHUC còn 2 chỉnh sửa cũ (3327 dời tâm 0,9 m, 3385 đổi yaw) nên đã đưa về đúng bản T trước khi kiểm |
| Bản sau K1 | `r2_L5_K1.csv` (66 hộp), khớp `r2_L5_T` từng hộp (so theo frame và vị trí) |
| Hộp đã sửa | 0 |
| Lỗi ghi audit | 1 dòng chờ phân xử (3422, E6, da_sua = khong) |

Cờ `checks.py` 3323 (E2) và 3327 (E7): cam06 thấy xe trắng đỗ sau hàng rào cây đỏ, hộp ôm đúng xe; cờ nhầm. 3324: LiDAR 46 điểm, rộng 2,4 m, dài 4,6 m khớp hộp. 3421, 3423: người đi bộ đúng chỗ.
