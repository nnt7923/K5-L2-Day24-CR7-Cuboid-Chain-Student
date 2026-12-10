# Guideline v1 · Nhóm CR7 · Day 24

Chủ guideline: PHU · Trạng thái: **chờ Coach duyệt** (TRUONG soạn, PHU đã review ngày 10/12). Khi Coach duyệt, PHU cập nhật cột trạng thái trong changelog và `cr_form.csv`. Áp dụng cho vòng 2. Mỗi thay đổi gắn một mã đề xuất trong `cr_form.csv`; chỉ thay đổi có trạng thái `da_duyet` mới có hiệu lực, đề xuất bị từ chối hoặc còn `cho_duyet` thì giữ nguyên câu của v0.

Phạm vi: mọi vật trong bán kính 50 m quanh LiDAR. 5 lớp cố định: **Car, Truck, Bus, Pedestrian, Cyclist**. Dùng cuboid **Shape**, kiểm đủ 4 view (Top, Side, Front, camera) trước khi lưu. Cổng QC vòng 2: chạy `checks.py` trên bản vừa lưu, sửa hết cờ hoặc ghi lý do giữ lại.

| Rule ID | Chủ đề | Quy tắc đo được | Mã lỗi khi sai |
| --- | --- | --- | --- |
| [R-CR7-1] | Che khuất | `occluded = 1` khi ≥ 20% thân vật bị che trên camera hoặc thiếu điểm LiDAR ở ≥ 20% chiều dài; ngược lại `0`. Vật bị che vẫn vẽ đủ kích thước thật theo Bảng 4.3, không co hộp theo phần điểm nhìn thấy. | E8, E3 |
| [R-CR7-2] | Thưa điểm và hộp ma | Vẽ hộp khi vật có ≥ 5 điểm LiDAR trong hộp **hoặc** thấy rõ trên camera trong 50 m. Hộp < 5 điểm và không thấy trên camera → xóa. **Hộp đè lên bụi cây, hàng rào, cột, tủ điện (đối chiếu camera) → xóa dù có ≥ 5 điểm; mục tiêu 0 hộp đè lên vật tĩnh ngoài 5 lớp.** *(ĐX-02)* Vật ≥ 5 điểm chưa có hộp → thêm. | E6 / E5 |
| [R-CR7-3] | Hướng đầu xe | Mũi tên yaw chỉ về **đầu** vật (đèn pha, kính lái; đèn hậu = đuôi; Pedestrian/Cyclist theo hướng mặt). Sai > 90° = ngược đầu (nặng); 30°–90° = lệch hướng (chính). Cạnh dài hộp song song trục cụm điểm, lệch ≤ 10°. | E1 |
| [R-CR7-4] | Đáy chạm đường | Đáy hộp cách hàng điểm mặt đường ≤ 0,3 m (mục tiêu ≤ 0,15 m) ở view Side. Hạ/nâng **cả hộp**, không kéo riêng cạnh đáy. **Sau mỗi lần chỉnh đáy, kiểm lại đỉnh hộp ở view Side cho ôm hết cụm điểm; sai số chiều cao ≤ 15%.** *(ĐX-01)* | E2, E3 |
| [R-CR7-5] | Ranh giới lớp | Car: dài ≤ 5,3 m và cao ≤ 2,1 m (sedan, SUV, bán tải cabin kép, van ≤ 7 chỗ). Truck: dài > 5,3 m **hoặc** cao > 2,1 m, hoặc có thùng hàng tách cabin. Bus: dài ≥ 10 m có nhiều cửa sổ khách. **Khi nới hộp Car vượt 5,3 m dài hoặc 2,1 m cao: đổi sang Truck/Bus nếu camera xác nhận, nếu không thì thu hộp lại; mục tiêu 0 hộp Car ngoài Bảng 4.3 ± 15%.** *(ĐX-03)* Cyclist: người **ngồi trên** xe hai bánh và điều khiển; người dắt xe, chân chạm đường = Pedestrian (sai Pedestrian ↔ Cyclist = nặng). | E4 |
| [R-CR7-6] | Kích thước và tâm | Mỗi chiều l/w/h ôm sát cụm điểm, lệch ≤ 15% so với vật và nằm trong khoảng Bảng 4.3 ± 15%. Tâm hộp lệch tâm cụm điểm ≤ 0,3 m ở Top. | E3 / E7 |

Mã lỗi giữ nguyên v0 (E1–E8, chưa thêm E9/E10). Ca mơ hồ: ghi bằng chứng vào `ghi_chu`, gắn "chờ phân xử", không tự đổi quy tắc.

## Changelog v0 → v1

| Mã đề xuất | Rule ID | Thay đổi | Căn cứ (audit_log_r1) | Trạng thái |
| --- | --- | --- | --- | --- |
| ĐX-01 | R-CR7-4 | Thêm bước kiểm đỉnh hộp sau khi chỉnh đáy, sai số chiều cao ≤ 15% | E3 10/43 lỗi; 6/7 lỗi E3 của L1 là chiều cao giữ theo pre-label sau khi hạ đáy | cho_duyet |
| ĐX-02 | R-CR7-2 | Xóa hộp đè lên vật tĩnh (bụi cây, hàng rào, cột, tủ điện) dù có ≥ 5 điểm | E6 7/43, E2 9/43; 11/12 hộp nghi xóa nhầm chiếu lên camera là bụi cây/cột | cho_duyet |
| ĐX-03 | R-CR7-5 | Bắt đổi lớp hoặc thu hộp khi Car bị nới vượt ngưỡng | E4 5/43; 2 hộp Car ở L2 bị phóng dài 9,55 m và 17,0 m | cho_duyet |

Ca chờ phân xử chưa thành đề xuất: xe máy đỗ trên vỉa hè không người lái (L5 s02f19, hộp pre-label 3342) và nhóm người cùng xe máy đứng ven đường (L5 s05f09) — chưa có quy tắc gán, giữ theo v0.
