# Chỉ số cải thiện vòng 2 · TRUONG

Chốt trước vòng 2 (rubric: "Cách tính 7 điểm cải thiện"). Vai: tác giả L1, gom audit và snapshot.

| Mục | Giá trị |
| --- | --- |
| Chỉ số | Số lỗi tác giả để sót trong phần L1, tính trên 10 hộp |
| Công thức (cố định cho cả hai vòng) | số dòng `audit_log_r<n>.csv` có `lat = L1`, `nguon_loi` ∈ {T, PL} ÷ số hộp trong `r<n>_L1_T.csv` × 10 |
| Nguồn đo | `audit_log_r1.csv` + `r1_L1_T.csv` (vòng 1); `audit_log_r2.csv` + `r2_L1_T.csv` (vòng 2) |
| Vòng 1 (cơ sở) | 12 ÷ 94 × 10 = **1,28** lỗi/10 hộp (E3 7, E7 2, E1 1, E4 1, E5 1) |
| Mục tiêu vòng 2 | **≤ 0,64** lỗi/10 hộp (giảm 50%) |
| Cách đạt | Sau mỗi lần chỉnh đáy, kiểm đỉnh hộp ở view Side; đối chiếu camera hướng đầu/đuôi cho mọi hộp đã xoay; quét camera tìm xe gần (≤ 30 m) chưa có hộp |

Ghi chú: cùng định nghĩa với `chi_so_vong2_LONG.md` để so được giữa các tác giả.
