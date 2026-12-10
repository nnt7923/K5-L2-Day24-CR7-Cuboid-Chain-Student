# Chỉ số cải thiện vòng 2 · LONG

Chốt trước vòng 2 (rubric: "Cách tính 7 điểm cải thiện"). Vai: tác giả L4, nghiệm thu QC5.

| Mục | Giá trị |
| --- | --- |
| Chỉ số | Số lỗi tác giả để sót trong phần L4, tính trên 10 hộp |
| Công thức (cố định cho cả hai vòng) | số dòng `audit_log_r<n>.csv` có `lat = L4`, `nguon_loi` ∈ {T, PL} ÷ số hộp trong `r<n>_L4_T.csv` × 10 |
| Nguồn đo | `audit_log_r1.csv` + `r1_L4_T.csv` (vòng 1); `audit_log_r2.csv` + `r2_L4_T.csv` (vòng 2) |
| Vòng 1 (cơ sở) | _điền sau khi K1 (HIEU) và K2 (TRUONG) kiểm xong L4_: (số dòng) ÷ 82 × 10 |
| Mục tiêu vòng 2 | Giảm ≥ 50% so với vòng 1 (điền số cụ thể khi có cơ sở) |
| Cách đạt | Trước khi lưu: soát từng hộp có cờ `checks.py`; đối chiếu camera cho mọi hộp bị xóa (tránh xóa nhầm vật thật → E5); bật `occluded` cho xe bị che ≥ 20% (R-CR7-1); kiểm Car/Truck theo ngưỡng 5,3 m / 2,1 m (R-CR7-5) |

Ghi chú: chỉ số tính cả lỗi pre-label tác giả không sửa (`PL`) vì tác giả chịu trách nhiệm bản `_T`.
