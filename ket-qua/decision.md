# Quyết định QC 5 · Nhóm CR7 · Day 24

**Quyết định: Rework** — Đã xác minh lỗi nặng trong phạm vi.

## Lô đã khóa

| Mục | Giá trị |
| --- | --- |
| Lô | CR7 · L1–L5 · 30 frame |
| Bộ snapshot v1 | seed=2412; nguon=r2_L*_K2.csv; sha256=32249e3269756be3; commit=45e687c; frame_kho=chua_co |
| Guideline | guideline_v1.md |
| Đã đối chiếu phiên bản và phạm vi | Có |
| Người ký | LONG (QA lead) xác nhận ngày 11/12 · TRUONG lập phiếu, Claude soi camera/LiDAR · 2026-12-11 07:02 |

## Mẫu cuboid (`qc5.csv`)

| Chỉ số | Số |
| --- | --- |
| Cuboid duy nhất đã kiểm | 60 |
| Mỗi phần việc | L1: 12, L2: 12, L3: 12, L4: 12, L5: 12 (ít nhất 12) |
| Ở frame khó | 0 / cần ≥ 6 |
| Truck/Bus trong mẫu · dải >30–50 m | 6 · 26 |
| Lỗi nặng / chính / nhẹ | 2 / 2 / 0 |
| Tỷ lệ lỗi chính | 2/60 = 3,3% (Wilson 95%: 0,9%–11,4%) |
| Cuboid chờ phân xử | 1 |

## Quét frame (`qc5-frames.csv`)

| Chỉ số | Số |
| --- | --- |
| Frame trong danh sách / đã quét | 5 / 5 |
| Frame có E5 xác minh / frame đã quét | 0/5 |
| E5 nặng (≤ 30 m) / E5 chính (>30–50 m) | 0 / 0 |
| Phát hiện chờ phân xử | 1 |
| Danh sách phủ mọi phần việc | Có |

## Căn cứ (luật mục 8.5, áp theo thứ tự)

1. Phạm vi: đã đối chiếu.
2. Lỗi nặng trong mẫu: 2; E5 nặng xác minh khi quét: 0.
3. Số liệu/nhật ký: đủ, khớp phạm vi.
4. Hạn ngạch: 60/60 hộp, ít nhất 12/10 mỗi phần việc, 0/6 ở frame khó, Truck/Bus và dải xa: đủ.
5. Lỗi chính 2/60 = 3,3% so với ngưỡng 5% (3/60 đạt, 4/60 Rework).
6. Quét 5/5 frame; chờ phân xử: 1 hộp, 1 phát hiện.

Lưu ý thống kê: với khoảng 60 mẫu, khoảng tin cậy Wilson 95% của tỷ lệ lỗi chính rộng vài điểm phần trăm; ranh giới 3/60 hay 4/60 là quy ước của lab, không phải bằng chứng chắc chắn lô ≤ 5%.

## Lỗi tìm thấy trong mẫu

| qc_id | Phần việc | Frame | Hộp | Mã | Mức | Bằng chứng |
| --- | --- | --- | --- | --- | --- | --- |
| Q001 | L1 | s01f03 | 5864 | E1 | nang | ngược đầu: cam05 thấy rõ mặt trước xe (lưới tản nhiệt, đèn pha, biển số trước) quay về camera, mặt đầu hộp nằm ở đuôi xe; cần xoay 180°; nhom_mau=ngau_nhien_phan_viec |
| Q008 | L1 | s01f49 | 6029 | E6 | chinh | hộp ma: cam05 chỉ thấy bụi cây và tán cây trên dải phân cách, không có người/xe hai bánh (ĐX-02); nhom_mau=ngau_nhien_phan_viec |
| Q009 | L1 | s01f49 | 6030 | E6 | chinh | hộp ma: cam05 chỉ thấy hàng cây cắt tỉa và thân cây, không có người/xe hai bánh (ĐX-02); nhom_mau=ngau_nhien_phan_viec |
| Q012 | L1 | s05f47 | 5945 | E1 | nang | ngược đầu: cam07 thấy cửa sau và biển số xe van, mặt đầu hộp nằm đúng phía đuôi xe; cần xoay 180°; nhom_mau=ngau_nhien_phan_viec |

## Phát hiện khi quét frame

| Phần việc | Frame | ID | Trạng thái | Mã | Mức | Bằng chứng |
| --- | --- | --- | --- | --- | --- | --- |
| L2 | s02f59 | F01 | cho_phan_xu | E5 | chinh | cụm 117 điểm ở (10,0; 23,2), cam09 thấy xe máy đỏ đỗ trên vỉa hè cạnh cột, không người lái; chưa có quy tắc gán xe đỗ không người lái |

## Việc tiếp theo

Rework L1: xoay 180° hộp 5864 (s01f03) và 5945 (s05f47), xóa 2 hộp ma Cyclist 6029, 6030 (s01f49); rà lại mọi Cyclist trên hàng cây và hướng mọi xe thấy đuôi/đầu trên camera ở cả 5 phần; phân xử Q007 (5894) và xe máy đỗ L2 s02f59; lấy mẫu QC5 lại sau khi sửa. Coach chưa chỉ định frame khó nên hạn ngạch frame khó (0/6) chưa đạt.
