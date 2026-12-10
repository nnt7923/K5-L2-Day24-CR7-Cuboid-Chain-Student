# Báo cáo điểm yếu v0 · Nhóm CR7

Nguồn: `audit_log_r1.csv` (43 dòng, 43 lỗi tìm thấy sau lượt 3; 6 dòng E5 không có hộp trong snapshot). Số hộp tác giả nộp (`r1_L<n>_T.csv`): L1 94, L2 58, L3 69, L4 82, L5 63 = 366 hộp.
Bảng 1–2 dựng bằng `scripts/audit_report.py` (`audit_report_r1.json`) và đếm lại trên nhật ký.

## Bảng 1 · Mã lỗi × tác giả (mọi dòng audit trong phần việc của tác giả, nguồn T hoặc PL)

| Tác giả | Phần | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Lỗi / 10 hộp |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| TRUONG | L1 | 1 | 0 | 7 | 1 | 1 | 0 | 2 | 0 | 12 | 12/94 × 10 = 1,28 |
| PHUC | L2 | 0 | 3 | 0 | 2 | 0 | 0 | 0 | 0 | 5 | 5/58 × 10 = 0,86 |
| PHU | L3 | 0 | 6 | 1 | 2 | 0 | 7 | 0 | 0 | 16 | 16/69 × 10 = 2,32 |
| LONG | L4 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 3 | 6 | 6/82 × 10 = 0,73 |
| HIEU | L5 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 4 | 4/63 × 10 = 0,63 |
| **Cả nhóm** | | 1 | 9 | 10 | 5 | 6 | 7 | 2 | 3 | **43** | 43/366 × 10 = 1,17 |

Nguồn lỗi: 32/43 là `PL` (pre-label tác giả chưa sửa), 11/43 là `T` (do tác giả sửa sai), 0/43 là `K1`.

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)

| Người kiểm (K1) | Phần | E1 | E2 | E3 | E4 | Tổng bỏ lọt | Gây thêm (K2 ghi nguồn K1) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PHUC | L1 | 1 | 0 | 0 | 0 | 1 | 0 |
| PHU | L2 | 0 | 1 | 0 | 0 | 1 | 0 |
| LONG | L3 | 0 | 6 | 1 | 2 | 9 | 0 |
| HIEU | L4 | 0 | 0 | 1 | 0 | 1 | 0 |
| TRUONG | L5 | 0 | 0 | 0 | 0 | 0 | 0 |

Ghi chú: K2 của L1 (PHU) không ghi lỗi nào cho hộp 4779 do K1 thêm (rộng 3,08 m, cao 2,31 m, ngoài khoảng Car) và K2 của L5 (PHUC) không ghi lỗi nào, nên cột "Gây thêm" có thể thấp hơn thực tế.

## Mỗi người một điểm yếu, một hành động

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra |
| --- | --- | --- | --- |
| TRUONG | E3 chiếm 7/12 lỗi của L1; 6/7 là chiều cao hộp giữ theo pre-label sau khi hạ đáy | Sau mỗi lần chỉnh đáy, kiểm đỉnh hộp ở view Side, ôm hết cụm điểm | Lỗi tác giả L1/10 hộp: 1,28 → ≤ 0,64 |
| PHUC | 70/85 cờ `checks.py` vòng 1 không khớp audit (1,91 cờ/10 hộp T+K1) | Mở từng cờ không khớp bằng `bev_viz.py`, siết `rule_class`, `rule_day`, `rule_spill` | Cờ không khớp/10 hộp: xem `chi_so_vong2_PHUC.md` |
| PHU | E2 6/16 và E6 7/16 lỗi của L3 (đáy lệch, hộp ma lơ lửng trên bụi cây) | Trước khi lưu: kiểm đáy mọi hộp ở view Side, xóa hộp có đáy lơ lửng > 0,3 m không có vật | Lỗi tác giả L3/10 hộp: 2,32 → ≤ 1,16 |
| LONG | E8 3/6 lỗi của L4 (xe bị che > 20% để `occluded = 0`) | Bật `occluded` theo R-CR7-1 cho mọi xe camera thấy bị che ≥ 20% | Lỗi tác giả L4/10 hộp: 0,73 → ≤ 0,37 |
| HIEU | E5 4/4 lỗi của L5: sót người đi bộ / xe máy ở 31–43 m | Quét camera vùng 30–50 m từng frame trước khi lưu | Lỗi tác giả L5/10 hộp: 0,63 → ≤ 0,32 |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất đổi quy tắc |
| --- | ---: | --- | --- |
| E3 | 10 (7 ở L1, 6 trong đó là chiều cao) | R-CR7-4 chỉ nói hạ/nâng cả hộp, không nói kiểm lại đỉnh | ĐX-01 |
| E2 + E6 | 9 + 7 | R-CR7-2 không nói xử lý hộp lơ lửng trên bụi cây, hàng rào | ĐX-02 |
| E4 | 5 (2 ca Car bị phóng dài 9,6–17 m) | R-CR7-5 không bắt đổi lớp khi tác giả nới hộp vượt ngưỡng | ĐX-03 |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng. Báo cáo v1 thêm cột "Kết quả vòng 2" và 3 dòng kết luận có số.
