# Chỉ số cải thiện vòng 2 · PHU

> NHÁP do TRUONG lập từ `audit_log_r1.csv` — PHU đọc lại, sửa hành động nếu muốn, rồi xóa dòng này. Giữ nguyên công thức để so được hai vòng.

Chốt trước vòng 2 (rubric: "Cách tính 7 điểm cải thiện"). Vai: tác giả L3, guideline.

| Mục | Giá trị |
| --- | --- |
| Chỉ số | Số lỗi tác giả để sót trong phần L3, tính trên 10 hộp |
| Công thức (cố định cho cả hai vòng) | số dòng `audit_log_r<n>.csv` có `lat = L3`, `nguon_loi` ∈ {T, PL} ÷ số hộp trong `r<n>_L3_T.csv` × 10 |
| Nguồn đo | `audit_log_r1.csv` + `r1_L3_T.csv` (vòng 1); `audit_log_r2.csv` + `r2_L3_T.csv` (vòng 2) |
| Vòng 1 (cơ sở) | 16 ÷ 69 × 10 = **2,32** lỗi/10 hộp (E2 6, E6 7, E4 2, E3 1) |
| Mục tiêu vòng 2 | **≤ 1,16** lỗi/10 hộp (giảm 50%) |
| Cách đạt | Trước khi lưu: kiểm đáy mọi hộp ở view Side (R-CR7-4); xóa hộp lơ lửng > 0,3 m trên bụi cây/hàng rào sau khi đối chiếu camera |
