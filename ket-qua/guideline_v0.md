# Guideline v0 · Nhóm CR7 · Day 24

Chủ guideline: PHU · Trạng thái: **chốt v0 ở T1** (áp dụng cho vòng 1). Sau mốc này chỉ đổi quy tắc qua `cr_form.csv` đã duyệt → `guideline_v1.md`.

Phạm vi: mọi vật trong bán kính 50 m quanh LiDAR. 5 lớp cố định: **Car, Truck, Bus, Pedestrian, Cyclist**. Dùng cuboid **Shape**, kiểm đủ 4 view (Top, Side, Front, camera) trước khi lưu.

| Rule ID | Chủ đề | Quy tắc đo được | Mã lỗi khi sai |
| --- | --- | --- | --- |
| [R-CR7-1] | Che khuất | `occluded = 1` khi ≥ 20% thân vật bị che trên camera hoặc thiếu điểm LiDAR ở ≥ 20% chiều dài; ngược lại `0`. Vật bị che vẫn vẽ đủ kích thước thật theo Bảng 4.3, không co hộp theo phần điểm nhìn thấy. | E8 (che khuất), E3 (co hộp) |
| [R-CR7-2] | Thưa điểm | Vẽ hộp khi vật có ≥ 5 điểm LiDAR trong hộp **hoặc** thấy rõ trên camera trong 50 m. Hộp < 5 điểm và không thấy trên camera → xóa (hộp ma). Vật ≥ 5 điểm chưa có hộp → thêm. | E6 / E5 |
| [R-CR7-3] | Hướng đầu xe | Mũi tên yaw chỉ về **đầu** vật (đèn pha, kính lái; đèn hậu = đuôi; Pedestrian/Cyclist theo hướng mặt). Sai > 90° = ngược đầu (nặng); 30°–90° = lệch hướng (chính). Cạnh dài hộp song song trục cụm điểm, lệch ≤ 10°. | E1 |
| [R-CR7-4] | Đáy chạm đường | Đáy hộp cách hàng điểm mặt đường ≤ 0,3 m (mục tiêu ≤ 0,15 m) ở view Side. Hạ/nâng **cả hộp**, không kéo riêng cạnh đáy. | E2 |
| [R-CR7-5] | Ranh giới Car/Truck | Car: dài ≤ 5,3 m và cao ≤ 2,1 m (sedan, SUV, bán tải cabin kép, van ≤ 7 chỗ). Truck: dài > 5,3 m **hoặc** cao > 2,1 m, hoặc có thùng hàng tách cabin. Bus: dài ≥ 10 m có nhiều cửa sổ khách. Cyclist: người **ngồi trên** xe hai bánh và điều khiển; người dắt xe, chân chạm đường = Pedestrian (sai Pedestrian ↔ Cyclist = nặng). | E4 |
| [R-CR7-6] | Kích thước và tâm | Mỗi chiều l/w/h ôm sát cụm điểm, lệch ≤ 15% so với vật và nằm trong khoảng Bảng 4.3 ± 15%. Tâm hộp lệch tâm cụm điểm ≤ 0,3 m ở Top. | E3 / E7 |

## Mã lỗi chốt (theo mục 8.1, chưa thêm E9/E10)

| Mã | Lỗi | Mức mặc định |
| --- | --- | --- |
| E1 | Sai hướng (> 90° ngược đầu / 30°–90° lệch) | nặng / chính |
| E2 | Sai đáy z > 0,3 m | chính |
| E3 | Sai kích thước > 15% hoặc ngoài Bảng 4.3 | chính |
| E4 | Sai lớp (Pedestrian ↔ Cyclist = nặng) | nặng / chính |
| E5 | Thiếu vật (≤ 30 m nặng, còn lại chính) | nặng / chính |
| E6 | Hộp ma / hộp trùng | chính |
| E7 | Lệch tâm > 0,3 m | chính |
| E8 | Sai thuộc tính che khuất | nhẹ |

Ca mơ hồ: ghi bằng chứng (số điểm, khoảng cách, view) vào `ghi_chu`, gắn "chờ phân xử", không tự đổi quy tắc. Mọi thay đổi phải qua `cr_form.csv` đã duyệt rồi mới vào v1.
