# Chỉ số cải thiện vòng 2 · PHUC

Chốt trước vòng 2 (rubric: "Cách tính 7 điểm cải thiện"). Vai: Sprint script.

| Mục | Giá trị |
| --- | --- |
| Chỉ số | Số cờ của `checks.py` không khớp dòng audit nào, tính trên 10 hộp |
| Công thức (cố định cho cả hai vòng) | (số cờ − số cờ khớp audit) ÷ số hộp trong snapshot T và K1 × 10 |
| Công cụ đo | `scripts/script_eval.py`, `checks.py` hiện hành ở mỗi vòng |
| Vòng 1 (cơ sở) | 1,56 cờ/10 hộp = (81 − 11) ÷ 449 × 10 |
| Phạm vi đo vòng 1 | Mới trên L1, L3, L5 (449 hộp). Cập nhật khi có đủ L2 và L4 |
| Mục tiêu vòng 2 | ≤ 1,00 cờ/10 hộp |
| Cách đạt | Mở từng cờ không khớp bằng `bev_viz.py`; siết hoặc bỏ điều kiện gây cờ nhầm ở `rule_day` (18 cờ nhầm), `rule_spill` (31) và `rule_class` (13); ghi từng thay đổi vào `script_report.md` |

Ghi chú: cờ không khớp audit là cận trên của cờ nhầm, vì có cờ đúng mà người kiểm cũng bỏ sót.
