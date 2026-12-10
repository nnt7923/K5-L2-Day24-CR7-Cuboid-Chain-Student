# Chỉ số cải thiện vòng 2 · PHU

Chốt trước vòng 2 (rubric: "Cách tính 7 điểm cải thiện"). Vai: tác giả L3, guideline. PHU chốt chỉ số này (bản đầu do TRUONG lập từ audit vòng 1).

| Mục | Giá trị |
| --- | --- |
| Chỉ số | Số lỗi tác giả để sót trong phần L3, tính trên 10 hộp |
| Công thức (cố định cho cả hai vòng) | số dòng `audit_log_r<n>.csv` có `lat = L3`, `nguon_loi` ∈ {T, PL} ÷ số hộp trong `r<n>_L3_T.csv` × 10 |
| Nguồn đo | `audit_log_r1.csv` + `r1_L3_T.csv` (vòng 1); `audit_log_r2.csv` + `r2_L3_T.csv` (vòng 2) |
| Vòng 1 (cơ sở) | 16 ÷ 69 × 10 = **2,32** lỗi/10 hộp (E2 6, E6 7, E4 2, E3 1) |
| Mục tiêu vòng 2 | **≤ 1,16** lỗi/10 hộp (giảm 50%) |
| Cách đạt | Trước khi lưu: kiểm đáy mọi hộp ở view Side (R-CR7-4); xóa hộp lơ lửng > 0,3 m trên bụi cây/hàng rào sau khi đối chiếu camera |

Ghi chú: 2/16 lỗi vòng 1 là E4 còn "chờ phân xử" (s03f06 #4836, #4837). Vòng 2 đếm theo cùng quy ước (mọi dòng `nguon_loi` ∈ {T, PL}, kể cả ca chờ phân xử) để hai vòng so được.
