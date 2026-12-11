# Session · Day 24 · Nhóm CR7

| Mục | Giá trị |
| --- | --- |
| Mã nhóm | CR7 |
| Lớp | L2 |
| SEED | 2412 (nhóm tự chọn frame theo hướng dẫn của Coach; script `local/chon_frame.py`: 6 frame/sequence, cách nhau ≥ 5, chia xen kẽ để mỗi phần việc có đủ 5 sequence) |
| SHA256 danh sách frame (`session.py` in ra) | `3379aef33f163f0ac22547414d8cc1a44e9956f6113c84dbbbe5180374a25096` |
| Số thành viên / phần việc | 5 / L1–L5, 6 frame mỗi phần |
| CVAT / SDK | CVAT 2.74.1 + cvat-sdk 2.74.x trên máy TRUONG (README yêu cầu ≥ 2.83; nhóm dùng bản đang cài, ghi nhận lệch phiên bản) |
| best_config.json dùng chung | `best_config.json` Day 14 của TRUONG (voxel 0,16; score_thr 0,4) |

## Thành viên và vai phụ trách

| STT | Bí danh | Tác giả phần việc | Vai phụ trách |
| --- | --- | --- | --- |
| 1 | TRUONG | L1 | Team lead · gom audit và snapshot |
| 2 | PHUC | L2 | Sprint script |
| 3 | PHU | L3 | Guideline và mã lỗi |
| 4 | LONG | L4 | Nghiệm thu QC 5 |
| 5 | HIEU | L5 | Sprint script |

## Lịch chuyền vòng 1

Chép từ `ket-qua/schedule.csv` sau khi chạy:

```sh
python scripts/session.py local/frames.txt TRUONG PHUC PHU LONG HIEU --out ket-qua/schedule.csv
```

| Phần việc | Frame | T | K1 | K2 | Task ID CVAT (máy T) |
| --- | --- | --- | --- | --- | --- |
| L1 | s01f03 s02f08 s03f28 s04f46 s05f47 s01f49 | TRUONG | PHUC | PHU | 38 |
| L2 | s02f03 s03f12 s04f40 s05f38 s01f39 s02f59 | PHUC | PHU | LONG | 37 |
| L3 | s03f06 s04f28 s05f22 s01f32 s02f31 s03f54 | PHU | LONG | HIEU | 37 |
| L4 | s04f06 s05f17 s01f23 s02f26 s03f46 s04f58 | LONG | HIEU | TRUONG | 25 |
| L5 | s05f09 s01f16 s02f19 s03f39 s04f51 s05f53 | HIEU | TRUONG | PHUC | 29 |

Lượt 2 của mỗi người = phần việc mình là K1; lượt 3 = phần việc mình là K2.

## Ghi chú cách làm

- L1 lượt T (TRUONG): TRUONG sửa tay 38 hộp trên CVAT; sau đó dùng script đo trên LiDAR (`checks.py` + đo mặt đường) để rà, áp thêm 19 thay đổi: xóa 6 hộp ma (5 hộp trùng xe gắn LiDAR, 1 hộp không còn điểm), đặt đáy chạm mặt đường cho 11 hộp, hoàn lại hướng 2 hộp bị xoay lệch khỏi cụm điểm. Cờ `checks.py` giảm từ 60 (r0) xuống 29 (r1_L1_T). Các ca còn lại cần đối chiếu camera.

## Lịch chuyền vòng 2

Tạo bằng `python scripts/session.py local/frames.txt TRUONG PHUC PHU LONG HIEU --round 2 --out ket-qua/schedule_r2.csv` (cùng SHA256 `3379aef3…5096`). Giữ tác giả và frame, đổi chỗ K1/K2; không ai kiểm phần việc của chính mình.

| Phần việc | T | K1 | K2 | Task ID (máy T) |
| --- | --- | --- | --- | --- |
| L1 | TRUONG | PHU | PHUC | 38 |
| L2 | PHUC | LONG | PHU | 37 |
| L3 | PHU | HIEU | LONG | 37 |
| L4 | LONG | TRUONG | HIEU | 25 |
| L5 | HIEU | PHUC | TRUONG | 29 |

## Ghi chú vòng 2 và QC5

- L2 vòng 2: lượt K1 (vai LONG) và K2 (vai PHU) do PHUC thao tác trên máy PHUC (commit `b9381af`, `8a8ed32`), nghĩa là tác giả tự kiểm phần việc của mình — trái quy định "không ai kiểm phần việc của chính mình". Nhật ký ghi `nguoi_kiem` theo vai trong lịch. LONG đã tự xem lại hộp 5781 và PHU đã tự xem lại hộp 5821 ngày 11/12, cả hai đồng ý (ghi trong `ghi_chu`).
- Nhiều lượt kiểm vòng 2 dùng Claude soi camera/LiDAR rồi người kiểm xác nhận; mỗi dòng nhật ký ghi rõ "Claude soi …, <người kiểm> đã xác nhận".
- Quy tắc nhóm: dòng chờ phân xử mà K2/nhóm kết luận "không lỗi" thì để trống mã lỗi và không tính vào chỉ số cải thiện (áp dụng cả hai vòng).
- QC5 (11/12): TRUONG lập thay QA lead LONG bằng `qc5_tool.py` (seed 2412), Claude soi 60 hộp mẫu và 5 frame quét trên camera/LiDAR; LONG (QA lead) đã xác nhận ngày 11/12. Coach chưa chỉ định frame khó. Kết quả **Rework** (2 hộp ngược đầu ở L1). Hồ sơ vòng 2, QC5 và slide được hoàn tất sau hạn 23:59 ngày 10/12.
