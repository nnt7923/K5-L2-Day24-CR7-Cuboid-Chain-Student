# CR7 · Day 24 · Chia việc

Repo nhóm: fork của Trường (sẽ đổi tên thành `K5-L2-DAY24-CR7-CuboidChain`). Ai chưa nhận lời mời collaborator thì báo Trường.

## 1. Mỗi người chuẩn bị ngay

1. Clone fork nhóm, dùng Python 3.11 trở lên.
2. Bật CVAT local (`http://localhost:8080`), cài `cvat-sdk` cùng phiên bản CVAT.
3. Tải Data-VF từ Coach, giải nén vào thư mục `data/` trong repo. **Mật khẩu: `ai20k`**. Dùng 7-Zip hoặc WinRAR cho nhanh. **Không commit zip và data.**
4. Chạy kiểm tra, thấy chữ **Sẵn sàng** là xong:
   ```
   python check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP --data-vf "data/Data-VF"
   ```
5. Đọc `ket-qua/guideline_v0.md` (1 trang, 6 quy tắc R-CR7-1…6) và bảng mã lỗi E1–E8.

## 2. Vai phụ trách

| Người | Bí danh | Vai |
| --- | --- | --- |
| Trường | TRUONG | Lead: chia lịch, gom audit và snapshot của cả nhóm, nộp bài |
| Phúc | PHUC | Sprint script: viết/đo luật trong `checks.py`, viết `script_report.md` |
| Phú | PHU | Guideline và mã lỗi: chốt `guideline_v0.md`, quản lý `cr_form.csv`, viết `guideline_v1.md` |
| Long | LONG | Nghiệm thu QC5: lấy mẫu ≥ 60 cuboid, quét frame, viết `decision.md` |
| Hiếu | HIEU | Sprint script cùng Phúc: chạy `script_eval.py`, `bev_viz.py`, kiểm cờ nhầm |

Trong file nhật ký và báo cáo chỉ ghi **bí danh** (TRUONG, PHUC…), không ghi tên đầy đủ.

## 3. Lịch chuyền: mỗi người làm gì ở từng lượt

Mỗi người là **tác giả (T)** của một phần việc 6 frame, task CVAT nằm **trên máy của tác giả**. Khi kiểm phần của ai thì **sang máy người đó**, không chuyển task.

| Người | Tác giả | Vòng 1 · Lượt 2 (K1) | Vòng 1 · Lượt 3 (K2) | Vòng 2 · Lượt 2 (K1) | Vòng 2 · Lượt 3 (K2) |
| --- | --- | --- | --- | --- | --- |
| Trường | L1 | L5 – máy Hiếu | L4 – máy Long | L4 – máy Long | L5 – máy Hiếu |
| Phúc | L2 | L1 – máy Trường | L5 – máy Hiếu | L5 – máy Hiếu | L1 – máy Trường |
| Phú | L3 | L2 – máy Phúc | L1 – máy Trường | L1 – máy Trường | L2 – máy Phúc |
| Long | L4 | L3 – máy Phú | L2 – máy Phúc | L2 – máy Phúc | L3 – máy Phú |
| Hiếu | L5 | L4 – máy Long | L3 – máy Phú | L3 – máy Phú | L4 – máy Long |

### Frame của từng phần việc (đã chia, SEED 2412)

| Phần | Tác giả | 6 frame |
| --- | --- | --- |
| L1 | Trường | s01f03 s02f08 s03f28 s04f46 s05f47 s01f49 |
| L2 | Phúc | s02f03 s03f12 s04f40 s05f38 s01f39 s02f59 |
| L3 | Phú | s03f06 s04f28 s05f22 s01f32 s02f31 s03f54 |
| L4 | Long | s04f06 s05f17 s01f23 s02f26 s03f46 s04f58 |
| L5 | Hiếu | s05f09 s01f16 s02f19 s03f39 s04f51 s05f53 |

Đã có trong repo: `ket-qua/schedule.csv` (git pull để lấy).

### Tạo task + pre-label + r0 bằng 1 cú nhấp đúp

Trường gửi kèm 3 file: `lam_r0.ps1`, `chay_L1.cmd`, `best_config.json`. Chép cả 3 vào thư mục `local\` của repo Day 24 (tạo nếu chưa có).

1. Mở `chay_L1.cmd` bằng Notepad, đổi `-Lat L1` thành phần của mình, lưu lại (đổi tên thành `chay_L2.cmd`… cho dễ nhớ).
2. Mở `lam_r0.ps1`, sửa dòng `$Day14 = "..."` thành đường dẫn repo Day 14 của mình.
3. Nhấp đúp file `.cmd`, gõ tên đăng nhập + mật khẩu CVAT. Script tự cài `cvat-sdk`/`torch` nếu thiếu, tạo task, chạy PointPillars, nạp nhãn và xuất `ket-qua\snapshots\r0_L<n>.csv`.
4. Gửi Trường **task ID** in ra ở dòng `XONG`. Không sửa gì trên CVAT trước khi xuất r0.

Lưu ý: CVAT của nhóm đang là bản 2.74 (README yêu cầu ≥ 2.83). Script tự cài SDK khớp bản CVAT đang chạy, không cần nâng cấp.

## 4. Việc theo từng chặng

**T1–T2 · Tạo task và nhãn gợi ý (mỗi người, trên máy mình)**
- Tạo task CVAT 3D cho 6 frame của mình bằng repo Day 14, chạy PointPillars, nạp nhãn gợi ý.
- Xuất ngay `ket-qua/snapshots/r0_L<n>.csv`. **Không sửa gì trước khi xuất r0.**
- Gửi Trường task ID.

**T3 · Vòng 1 (3 lượt, mỗi lượt khoảng 15 phút)**
- Lượt 1: sửa nhãn phần của mình theo guideline → xuất `r1_L<n>_T.csv`.
- Lượt 2: sang máy người mình làm K1, kiểm từng hộp ở 4 view + camera, sửa và **ghi mỗi lỗi một dòng nhật ký** → xuất `r1_L<n>_K1.csv`.
- Lượt 3: sang máy người mình làm K2, bắt cả lỗi K1 làm hỏng (`nguon_loi` = T, K1 hoặc PL) → xuất `r1_L<n>_K2.csv`.
- **Xuất snapshot ngay khi lưu, trước khi đổi máy.** Gửi dòng nhật ký cho Trường gom vào `audit_log_r1.csv`.

**T4–T5 · Luật và đề xuất**
- Phúc + Hiếu: đo `checks.py` trên snapshot vòng 1, viết `script_report.md`.
- Phú: gom đề xuất đổi quy tắc vào `cr_form.csv`, nhóm duyệt xong mới viết `guideline_v1.md`.
- **Mỗi người chốt 1 chỉ số và mục tiêu cho vòng 2** (ví dụ: số lỗi trên 10 hộp giảm từ 4 xuống 2). Gửi Trường trước khi vào vòng 2. Phần này chiếm 7 điểm.

**T6 · Vòng 2**
- Giữ phần việc cũ, đổi người kiểm theo bảng ở mục 3.
- Trước khi chuyển máy, chạy `checks.py` trên bản vừa lưu, xử lý cờ.
- Xuất `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`, ghi `audit_log_r2.csv`.

**T7–T9 · Nghiệm thu và nộp**
- Long dẫn QC5, cả nhóm cùng lấy mẫu và quét frame.
- Trường gom `gold_report.md`, `present.pdf` 5 slide và nộp.
- Mỗi người làm exit ticket và **tự nộp link fork lên LMS**.

## 5. Nhớ kỹ

- Mọi kết luận phải có số (tử số / mẫu số). Thiếu số bị trừ 5 điểm/câu.
- Không xếp hạng người kiểm, không tự đổi quy tắc ngoài `cr_form.csv`.
- Không commit dữ liệu Coach, ảnh camera, ảnh chụp CVAT hay ảnh BEV.
- Ca mơ hồ: ghi bằng chứng vào `ghi_chu`, gắn "chờ phân xử".
