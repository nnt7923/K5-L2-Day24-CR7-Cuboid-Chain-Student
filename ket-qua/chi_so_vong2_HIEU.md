# Chỉ số cải thiện vòng 2 · HIEU

> NHÁP do TRUONG lập từ `audit_log_r1.csv` — HIEU đọc lại, sửa hành động nếu muốn, rồi xóa dòng này. Giữ nguyên công thức để so được hai vòng.

Chốt trước vòng 2 (rubric: "Cách tính 7 điểm cải thiện"). Vai: tác giả L5, sprint script.

| Mục | Giá trị |
| --- | --- |
| Chỉ số | Số lỗi tác giả để sót trong phần L5, tính trên 10 hộp |
| Công thức (cố định cho cả hai vòng) | số dòng `audit_log_r<n>.csv` có `lat = L5`, `nguon_loi` ∈ {T, PL} ÷ số hộp trong `r<n>_L5_T.csv` × 10 |
| Nguồn đo | `audit_log_r1.csv` + `r1_L5_T.csv` (vòng 1); `audit_log_r2.csv` + `r2_L5_T.csv` (vòng 2) |
| Vòng 1 (cơ sở) | 4 ÷ 63 × 10 = **0,63** lỗi/10 hộp (E5 4 (người đi bộ/xe máy ở 31–43 m)) |
| Mục tiêu vòng 2 | **≤ 0,32** lỗi/10 hộp (giảm 50%) |
| Cách đạt | Quét camera vùng 30–50 m của từng frame trước khi lưu; thêm hộp cho người đi bộ, xe máy có ≥ 15 điểm |
