# Báo cáo script · Nhóm CR7 · Day 24 (BẢN NHÁP vòng 1)

Người viết: PHUC (cùng HIEU). `checks.py` hiện có 9 luật (thêm `rule_class`; sửa `rule_day`, `rule_axis`, `rule_spill`).

> **Phạm vi số liệu:** mới đo trên L1, L3, L5 (snapshot T và K1, 449 hộp). Chưa có đủ L2, L4 nên chưa phải số cuối. Cập nhật sau khi nhóm có đủ snapshot vòng 1.

## 1. Kết quả tổng

| Chỉ số | Bản đầu | Sau khi nâng cấp |
| --- | --- | --- |
| Số cờ | 114 | 56 |
| Cờ khớp audit | 8 | 15 |
| Recall (khớp / dòng audit đối chiếu được) | 8/27 = 0,296 | 15/27 = 0,556 |
| Precision tối thiểu (khớp / số cờ) | 8/114 = 0,070 | 15/56 = 0,268 |
| Cờ không khớp trên 10 hộp (chỉ số cải thiện của PHUC) | 106/449 × 10 = 2,36 | 41/449 × 10 = 0,91 |

27 dòng audit đối chiếu được; 5 dòng E5 (thiếu vật) nằm ngoài mẫu vì hộp chưa tồn tại trong snapshot. Precision ở đây là cận dưới: cờ không có dòng audit có thể là lỗi người kiểm cũng bỏ sót.

## 2. Theo mã lỗi (sau khi nâng cấp)

| Mã | Recall (khớp/audit) | Số cờ | Precision tối thiểu |
| --- | --- | --- | --- |
| E1 | 0/1 = 0,000 | 6 | 0/6 = 0,000 |
| E2 | 5/6 = 0,833 | 17 | 5/17 = 0,294 |
| E3 | 1/8 = 0,125 | 3 | 1/3 = 0,333 |
| E4 | 3/3 = 1,000 | 15 | 3/15 = 0,200 |
| E6 | 4/7 = 0,571 | 4 | 4/4 = 1,000 |
| E7 | 2/2 = 1,000 | 11 | 2/11 = 0,182 |

## 3. Theo luật

| Luật | Mã | Số cờ | Khớp | Precision tối thiểu |
| --- | --- | --- | --- | --- |
| `rule_axis` | E1 | 6 | 0 | 0/6 = 0,000 |
| `rule_class` (mới) | E4 | 15 | 3 | 3/15 = 0,200 |
| `rule_day` | E2, E6 | 21 | 9 | 9/21 = 0,429 |
| `rule_size` | E3 | 3 | 1 | 1/3 = 0,333 |
| `rule_spill` | E7 | 11 | 2 | 2/11 = 0,182 |
| `rule_pts`, `rule_dup`, `rule_ghost`, `rule_flip` | E6, E1 | 0 | 0 | null (không có cờ) |

## 4. Thay đổi so với bản đầu

| Thay đổi | Trước → sau |
| --- | --- |
| Thêm `rule_class` (E4): Car mà cụm điểm ≥ 100 điểm và cao > 2,1 m thì nghi Truck; Truck mà cụm dài ≤ 5,3 m và cao ≤ 2,0 m thì nghi Car (R-CR7-5) | Recall E4: 0/3 → 3/3 |
| Siết `rule_axis`: chỉ kết luận khi cụm điểm sạch (≤ 1,25 lần số điểm trong hộp) và tỉ lệ trục ≥ 4,0 (trước 2,5) | Số cờ: 35 → 6 |
| `rule_spill`: ≥ 10 điểm trong hộp, vành ngoài > 50% (trước > 30%), chỉ áp dụng cho Car, Truck, Bus (Cyclist/Pedestrian hẹp nên vành luôn bắt thêm người lái) | Số cờ: 53 → 11, vẫn giữ 2/2 ca E7 |
| `rule_day`: bỏ cờ khi đáy cách mặt đường ước tính > 2 m (ước lượng mặt đường sai); đáy cao hơn mặt đường > 0,5 m thì gắn E6 (hộp ma/lơ lửng, theo cách nhóm ghi audit) thay vì E2 | Recall E6: 0/7 → 4/7; cờ E2: 23 → 17 |

**Cảnh báo về độ tin cậy:** các ngưỡng được chỉnh trên chính 27 dòng audit này (E7 chỉ có 2 ca, E6 có 7 ca), nên con số tốt lên có thể một phần do chỉnh theo mẫu. Cần đo lại trên L2, L4 và vòng 2 trước khi tin.

## 5. Ví dụ cờ đúng

| Snapshot | Hộp | Cờ | Bằng chứng |
| --- | --- | --- | --- |
| r1_L1_T | s01f03 · 4690 | E4 (`rule_class`) | Car nhưng cụm điểm cao 2,9 m > 2,1 m; sau khi K1 sửa thành Truck dài 5,98 m, cao 2,93 m |
| r1_L1_T | s04f46 · 4762 | E7 (`rule_spill`) | Tâm lệch cụm điểm 1,33 m (dx +1,12; dy −0,73) > 0,3 m |
| r1_L3_T | s02f31 · 4757 | E6 (`rule_day`) | Cyclist 91 điểm, đáy cao hơn mặt đường 0,77 m; K1 xóa là hộp ma (R-CR7-2) |

## 6. Ví dụ cờ nhầm (đã mở `bev_viz.py`, ảnh ở `local/bev/r1_L1_T/`)

| Snapshot | Hộp | Cờ | Quan sát trên BEV |
| --- | --- | --- | --- |
| r1_L1_T | s03f28 · 4752 | E4 (`rule_class`), không có trong audit | Car 4,23×1,86×1,49 m, 317 điểm trong hộp. Phía trên hộp có điểm rải rác tới khoảng 2 m (cây/hàng rào bên đường) nên chiều cao cụm vượt 2,1 m. Hộp không có nóc xe rõ, nhiều khả năng là hộp ma (E6) hơn là sai lớp. Vẫn còn bị cờ |
| r1_L1_T | s02f08 · 4731 | E4 (`rule_class`), không có trong audit | Car 3,83×1,81×1,41 m, chỉ 38 điểm thưa; điểm cao hơn thuộc vật khác. Cờ nhầm do cụm lẫn. Đã hết cờ sau khi thêm điều kiện ≥ 100 điểm |

## 7. Điểm yếu có số và hành động

| Điểm yếu | Số liệu | Hành động đo được |
| --- | --- | --- |
| E1 ngược đầu 180° không bắt được | recall 0/1; PCA chỉ biết trục, không biết đầu/đuôi; `rule_axis` 0/6 | Thêm luật dùng vị trí đèn pha/đèn hậu hoặc hướng di chuyển |
| E3 sai kích thước trong khoảng Bảng 4.3 | recall 1/8 | Thêm luật so kích thước hộp với cụm điểm |
| E6 còn thiếu | recall 4/7; 3 hộp ma có đáy lệch ≤ 0,5 m không bị bắt | Thêm luật nhận dạng hình khối cụm điểm |
| `rule_class` còn cờ nhầm | 15 cờ, 3 khớp (0,200) | Giới hạn cụm điểm theo phương ngang quanh hộp để không dính cây/vật cao phía trên |
| `rule_spill` còn cờ nhầm | 11 cờ, 2 khớp (0,182) | Mở từng cờ bằng `bev_viz.py` và thêm điều kiện loại |

Chỉ số cải thiện của PHUC: xem [chi_so_vong2_PHUC.md](chi_so_vong2_PHUC.md). Cơ sở vòng 1 trong file đó (1,56) đo bằng bản `checks.py` ngay trước các thay đổi ở mục 4 cho `rule_day` và `rule_spill`; cần đo lại vòng 2 bằng `script_eval.py` trên dữ liệu vòng 2.
