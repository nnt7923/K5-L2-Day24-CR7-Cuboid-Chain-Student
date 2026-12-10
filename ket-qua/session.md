# Session · Day 24 · Nhóm CR7

| Mục | Giá trị |
| --- | --- |
| Mã nhóm | CR7 |
| Lớp | L2 |
| SEED (coach cấp) | _điền_ |
| SHA256 danh sách frame (`session.py` in ra) | _điền_ |
| Số thành viên / phần việc | 5 / L1–L5, 6 frame mỗi phần |
| CVAT / SDK | CVAT 2.83.0 / cvat-sdk 2.83.0 |
| best_config.json dùng chung | _điền (hoặc "mặc định")_ |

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
| L1 | | TRUONG | PHUC | PHU | |
| L2 | | PHUC | PHU | LONG | |
| L3 | | PHU | LONG | HIEU | |
| L4 | | LONG | HIEU | TRUONG | |
| L5 | | HIEU | TRUONG | PHUC | |

Lượt 2 của mỗi người = phần việc mình là K1; lượt 3 = phần việc mình là K2.
