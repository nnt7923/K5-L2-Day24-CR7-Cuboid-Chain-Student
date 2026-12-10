# Lượt K2 vòng 2 · L1 · PHUC (máy PHUC, task 38)

| Mục | Giá trị |
| --- | --- |
| Bản kiểm | `r2_L1_K1.csv` (PHU, 71 hộp sau khi xóa 24 hộp ma). Task 38 trên máy PHUC còn bản K1 cũ nên đã đưa về đúng `r2_L1_K1` (khớp 71/71) trước khi kiểm |
| Bản sau K2 | `r2_L1_K2.csv` (71 hộp), chỉ khác `r2_L1_K1` ở hộp 4690 (yaw 270° → 90°) |
| Cờ `checks.py` | 5 cờ trước và sau (không cờ nào do lượt K2 xử lý) |
| Lỗi ghi audit | 3 dòng: 4690 E1 (đã sửa), 4731 E4 và 4762 E7 (chờ phân xử, chưa sửa) |

Phần kiểm: 24 hộp Phú xóa đã đối chiếu 3 hộp lớn nhất (4751, 4775, 4776), đều là hàng cây cắt tỉa, đồng ý xóa. 4709, 4710, 4697: camera bị gương xe che hoặc đám đông, giữ.
