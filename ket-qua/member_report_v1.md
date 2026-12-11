# Báo cáo điểm yếu v1 · Nhóm CR7

Nguồn: `audit_log_r1.csv` (43 dòng), `audit_log_r2.csv` (dòng có mã lỗi; dòng 4911 phân xử "không lỗi" không tính), snapshot `r<n>_L<k>_T.csv`. Cùng công thức ở hai vòng như trong `chi_so_vong2_*.md`.
L5 K2 vòng 2 (TRUONG) không ghi thêm lỗi tác giả (3422 phân xử là người đi bộ thật).

## Mỗi người: điểm yếu → hành động → kết quả vòng 2

| Thành viên | Điểm yếu vòng 1 (có số) | Hành động vòng 2 | Vòng 1 | Mục tiêu | Vòng 2 | Mức đạt (rubric) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| TRUONG (L1) | E3 7/12 lỗi, chiều cao giữ theo pre-label | Kiểm đỉnh hộp sau khi chỉnh đáy; soi hướng xe trên camera | 12/94 × 10 = 1,28 | ≤ 0,64 | 27/95 × 10 = **2,84** | **0%** (xấu đi) |
| PHUC (script) | Cờ không khớp audit nhiều | Siết `rule_class`, `rule_day`, `rule_spill`; thêm `rule_top` | 1,56 (cơ sở đã chốt) | ≤ 1,00 | (49 − 5)/700 × 10 = **0,63** | **100%** |
| PHU (L3) | E2 6/16, E6 7/16 | Kiểm đáy ở view Side, xóa hộp ma trên bụi cây | 16/69 × 10 = 2,32 | ≤ 1,16 | 11/62 × 10 = **1,77** | **47%** |
| LONG (L4) | E8 3/6 (occluded) | Bật occluded theo R-CR7-1 | 6/82 × 10 = 0,73 | ≤ 0,36 | 5/83 × 10 = **0,60** | **35%** |
| HIEU (L5) | E5 4/4 (sót người ở 30–50 m) | Quét camera vùng 30–50 m | 4/63 × 10 = 0,63 | ≤ 0,32 | 1/66 × 10 = **0,15** | **100%** |

Điểm cải thiện nhóm (tạm tính) = 7 × (0 + 1 + 0,47 + 0,35 + 1) / 5 = **3,95 / 7**.

Ghi chú về số của PHUC: cơ sở 1,56 đo trên L1, L3, L5 (449 hộp) trước khi đủ dữ liệu; đo lại vòng 1 trên đủ 5 phần (cùng `checks.py` vòng 1) là (85 − 19)/730 × 10 = 0,90. Vòng 2 dùng `checks.py` mới (thêm `rule_top`).

## 3 kết luận có số

1. **Hộp ma trên bụi cây là lỗi lớn nhất còn sót sau vòng 1:** K1 vòng 2 của L1 xóa 24 hộp ma (15 Cyclist, 9 Car) mà cả 3 lượt vòng 1 bỏ qua; L3, L4, L2 xóa thêm 3, 1, 1 hộp. Chỉ số của TRUONG tăng từ 1,28 lên 2,84 vì 24 lỗi `PL` này.
2. **Ngược đầu là lỗi bị bỏ lọt nhiều thứ hai:** vòng 2 tìm 10 xe ngược đầu (L3: 5, L1: 4 ở lượt T + 1 ở K2) mà vòng 1 không bắt; R_AXIS của `checks.py` có 0/6 cờ khớp ở cả hai vòng, nên phải soi camera.
3. **Script kém đi ở vòng 2:** recall 19/37 = 0,51 → 5/44 = 0,11; precision tối thiểu 0,22 → 0,10. Lỗi vòng 2 chủ yếu là hộp ma trên cây (E6), loại mà các luật hiện có không nhắm tới.
