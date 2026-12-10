"""Công cụ QC 5 của nhóm CR7 (QA lead: LONG).

Ba lệnh, chạy từ gốc repo:

  sample   Bốc mẫu cuboid có hạn ngạch từ bộ snapshot v1 (r2_L<n>_K2.csv) -> ket-qua/qc5.csv
           >= 60 hộp trong 50 m, >= 10 mỗi phần việc, >= 6 ở frame khó (coach chỉ định),
           >= 1 Truck/Bus nếu có, có cả dải >30-50 m nếu có. Ngẫu nhiên trong từng nhóm, ghi seed.
  frames   Chốt danh sách quét E5 trước khi quét -> ket-qua/qc5-frames.csv
           >= 1 frame mỗi phần việc, ưu tiên frame thưa (ít hộp nhất). Kèm gợi ý cụm điểm
           chưa có hộp (local/qc5_e5_hints.csv) để người quét mở đúng chỗ trong CVAT.
  summary  Đọc hai CSV đã điền, tính các ô của Phiếu QC 5 (docs/qc5.html), áp luật quyết định
           mục 8.5 theo đúng thứ tự và ghi ket-qua/decision.md.

Quy ước điền (người kiểm điền sau khi xem CVAT):
  qc5.csv        dung_sai = dat | khong_dat ; ma_loi = E1..E8 hoặc trống nếu hộp đạt ;
                 muc = nang | chinh | nhe (mức cao nhất đã xác minh của hộp) ;
                 ambiguous_pending = yes | no ; ghi_chu = bằng chứng (view, số đo).
  qc5-frames.csv mỗi frame trong danh sách có ít nhất một dòng. trang_thai =
                 chua_quet | khong_phat_hien | xac_minh | cho_phan_xu ; mỗi phát hiện một dòng
                 (finding_id F01, F02...), E5 <= 30 m là nang, > 30-50 m là chinh.
"""

import argparse
import csv
import datetime as dt
import hashlib
import math
import random
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ket-qua"
QC5_FIELDS = "qc_id,lat,frame,box_id,class,dist_m,dung_sai,ma_loi,muc,rule_id,ambiguous_pending,ghi_chu".split(",")
FRAME_FIELDS = ("lat,frame,finding_id,trang_thai,class,dist_m,ma_loi,muc,rule_id,bang_chung,"
                "nguoi_kiem,nguoi_phan_xu,ghi_chu").split(",")
RANGE_M = 50.0


# ---------- chung ----------
def read_schedule(path):
    with open(path, newline="", encoding="utf-8-sig") as h:
        return {r["lat"]: r["frames"].split() for r in csv.DictReader(h)}


def snapshot_path(snap_dir, part, rnd, stage):
    return snap_dir / f"r{rnd}_{part}_{stage}.csv"


def read_boxes(path, part, frames):
    out = []
    with open(path, newline="", encoding="utf-8-sig") as h:
        for r in csv.DictReader(h):
            if r["frame"] not in frames:
                raise SystemExit(f"{path}: frame {r['frame']} không thuộc {part}")
            d = math.hypot(float(r["x"]), float(r["y"]))
            if d <= RANGE_M:
                out.append(dict(r, lat=part, dist=d))
    return out


def sha256_files(paths):
    h = hashlib.sha256()
    for p in sorted(paths):
        h.update(p.name.encode())
        h.update(p.read_bytes())
    return h.hexdigest()


def git_head():
    try:
        return subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "?"


def write_csv(path, fields, rows, force):
    if path.exists() and path.stat().st_size > len(",".join(fields)) + 2 and not force:
        raise SystemExit(f"{path} đã có dữ liệu. Thêm --force nếu muốn ghi đè (mất phần đã điền).")
    with open(path, "w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


# ---------- sample ----------
def cmd_sample(a):
    sched = read_schedule(a.schedule)
    traps = set(a.trap_frames.split()) if a.trap_frames else set()
    unknown = traps - {f for fs in sched.values() for f in fs}
    if unknown:
        raise SystemExit(f"Frame khó không thuộc lô: {sorted(unknown)}")
    pool, files = [], []
    for part, frames in sorted(sched.items()):
        p = snapshot_path(a.snapshots, part, a.round, a.stage)
        if not p.exists():
            raise SystemExit(f"Thiếu {p}. QC5 cần đủ bộ snapshot v1 của mọi phần việc.")
        files.append(p)
        pool += read_boxes(p, part, set(frames))
    rng = random.Random(a.seed)
    key = lambda b: (b["lat"], b["frame"], b["id"])
    chosen = {}

    def take(cands, k, why):
        cands = sorted((b for b in cands if key(b) not in chosen), key=key)
        rng.shuffle(cands)
        for b in cands[:k]:
            chosen[key(b)] = why

    # 1) frame khó, 2) Truck/Bus, 3) dải >30-50 m mỗi phần việc, 4) đủ hạn ngạch mỗi phần việc, 5) bù tổng
    take([b for b in pool if b["frame"] in traps], a.min_traps, "frame_kho")
    take([b for b in pool if b["class"] in ("Truck", "Bus")], a.min_heavy, "truck_bus")
    per_part = max(a.min_per_part, math.ceil(a.n / len(sched)))
    for part in sorted(sched):
        mine = [b for b in pool if b["lat"] == part]
        take([b for b in mine if b["dist"] > 30], a.far_per_part, "xa_30_50m")
        have = sum(1 for k in chosen if k[0] == part)
        take(mine, per_part - have, "ngau_nhien_phan_viec")
    take(pool, a.n - len(chosen), "bu_tong")

    rows = []
    for i, b in enumerate(sorted((b for b in pool if key(b) in chosen), key=key), 1):
        rows.append({"qc_id": f"Q{i:03d}", "lat": b["lat"], "frame": b["frame"], "box_id": b["id"],
                     "class": b["class"], "dist_m": f"{b['dist']:.1f}", "dung_sai": "", "ma_loi": "",
                     "muc": "", "rule_id": "", "ambiguous_pending": "no",
                     "ghi_chu": f"nhom_mau={chosen[key(b)]}"})
    write_csv(a.out, QC5_FIELDS, rows, a.force)

    by_part = Counter(r["lat"] for r in rows)
    n_trap = sum(r["frame"] in traps for r in rows)
    n_heavy = sum(r["class"] in ("Truck", "Bus") for r in rows)
    n_far = sum(float(r["dist_m"]) > 30 for r in rows)
    meta = (f"seed={a.seed}; nguon=r{a.round}_L*_{a.stage}.csv; sha256={sha256_files(files)[:16]}; "
            f"commit={git_head()}; frame_kho={' '.join(sorted(traps)) or 'chua_co'}")
    print(f"Đã ghi {len(rows)} hộp -> {a.out}")
    print(f"  mỗi phần việc: {dict(sorted(by_part.items()))} (min {min(by_part.values())})")
    print(f"  frame khó: {n_trap} | Truck/Bus: {n_heavy} (lô có {sum(b['class'] in ('Truck','Bus') for b in pool)}) "
          f"| >30-50 m: {n_far} (lô có {sum(b['dist'] > 30 for b in pool)})")
    print(f"  {meta}")
    if not traps:
        print("  CẢNH BÁO: chưa có danh sách frame khó của coach (--trap-frames). Phiếu sẽ Hold.")
    (ROOT / "local").mkdir(exist_ok=True)
    (ROOT / "local" / "qc5_sample_meta.txt").write_text(meta + "\n", encoding="utf-8")


# ---------- frames ----------
def load_points(data_vf, frame):
    seq, idx = int(frame[1:3]), int(frame[4:6])
    files = sorted((data_vf / f"sequence_{seq:02d}" / "lidar").glob("*.bin"))
    return np.fromfile(files[idx], dtype="<f4").reshape(-1, 4)


def inside_any(pts, boxes, pad=0.5):
    hit = np.zeros(len(pts), bool)
    for b in boxes:
        x, y, yaw = float(b["x"]), float(b["y"]), float(b["yaw"])
        c, s = math.cos(yaw), math.sin(yaw)
        dx, dy = pts[:, 0] - x, pts[:, 1] - y
        u, v = np.abs(c * dx + s * dy), np.abs(-s * dx + c * dy)
        hit |= (u <= float(b["l"]) / 2 + pad) & (v <= float(b["w"]) / 2 + pad)
    return hit


def e5_hints(points, boxes, cell=0.4):
    """Cụm điểm nhô khỏi mặt đất, cao như xe/người, chưa nằm trong hộp nào. Chỉ là gợi ý."""
    p = points[np.hypot(points[:, 0], points[:, 1]) <= RANGE_M]
    p = p[np.hypot(p[:, 0], p[:, 1]) > 3.0]          # bỏ thân xe ego
    ij = np.floor(p[:, :2] / 2.0).astype(int)          # mặt đất cục bộ theo ô 2 m
    ground = defaultdict(lambda: np.inf)
    for (i, j), z in zip(map(tuple, ij), p[:, 2]):
        ground[(i, j)] = min(ground[(i, j)], z)
    g = np.array([ground[t] for t in map(tuple, ij)])
    above = p[(p[:, 2] - g > 0.3) & (p[:, 2] - g < 4.0)]
    above = above[~inside_any(above, boxes)]
    cells = defaultdict(list)
    for k, q in enumerate(np.floor(above[:, :2] / cell).astype(int)):
        cells[tuple(q)].append(k)
    seen, out = set(), []
    for start in cells:
        if start in seen:
            continue
        stack, members = [start], []
        seen.add(start)
        while stack:
            c = stack.pop()
            members += cells[c]
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    n = (c[0] + dx, c[1] + dy)
                    if n in cells and n not in seen:
                        seen.add(n)
                        stack.append(n)
        q = above[members]
        if len(q) < 15:
            continue
        ext = q[:, :2].max(0) - q[:, :2].min(0)
        size, height = float(max(ext)), float(q[:, 2].max() - q[:, 2].min())
        if not (0.4 <= size <= 12 and 0.8 <= height <= 4.0) or min(ext) > 3.2:
            continue
        cx, cy = q[:, :2].mean(0)
        out.append({"x": round(float(cx), 1), "y": round(float(cy), 1),
                    "dist_m": round(math.hypot(cx, cy), 1), "points": len(q),
                    "size_m": round(size, 1), "height_m": round(height, 1)})
    return sorted(out, key=lambda h: (-h["points"]))


def cmd_frames(a):
    sched = read_schedule(a.schedule)
    rng = random.Random(a.seed)
    rows, hints = [], []
    for part, frames in sorted(sched.items()):
        p = snapshot_path(a.snapshots, part, a.round, a.stage)
        if not p.exists():
            raise SystemExit(f"Thiếu {p}.")
        boxes = read_boxes(p, part, set(frames))
        count = Counter(b["frame"] for b in boxes)
        ordered = sorted(frames, key=lambda f: (count.get(f, 0), f))
        pick = ordered[:1]                                    # frame thưa nhất
        rest = [f for f in frames if f not in pick]
        rng.shuffle(rest)
        pick += rest[:max(0, a.per_part - 1)]                 # thêm ngẫu nhiên nếu cần
        for f in pick:
            rows.append({"lat": part, "frame": f, "finding_id": "", "trang_thai": "chua_quet",
                         "class": "", "dist_m": "", "ma_loi": "", "muc": "", "rule_id": "",
                         "bang_chung": "", "nguoi_kiem": "", "nguoi_phan_xu": "",
                         "ghi_chu": f"{count.get(f, 0)} hộp trong 50 m; chọn {'thưa nhất' if f == pick[0] else 'ngẫu nhiên'}"})
            if a.data_vf:
                fb = [b for b in boxes if b["frame"] == f]
                for h in e5_hints(load_points(a.data_vf, f), fb)[:a.max_hints]:
                    hints.append(dict(lat=part, frame=f, **h))
    write_csv(a.out, FRAME_FIELDS, rows, a.force)
    print(f"Đã ghi {len(rows)} frame cần quét -> {a.out}: " + ", ".join(f"{r['lat']} {r['frame']}" for r in rows))
    if a.data_vf:
        hp = ROOT / "local" / "qc5_e5_hints.csv"
        hp.parent.mkdir(exist_ok=True)
        with open(hp, "w", newline="", encoding="utf-8") as h:
            w = csv.DictWriter(h, fieldnames=["lat", "frame", "x", "y", "dist_m", "points", "size_m", "height_m"],
                               lineterminator="\n")
            w.writeheader()
            w.writerows(hints)
        print(f"Gợi ý {len(hints)} cụm điểm chưa có hộp -> {hp} (có cả cây, cột, tường: phải xem camera)")


# ---------- summary ----------
def decide(d):
    """Chép đúng thứ tự luật của docs/qc5.html."""
    if d["scope"] != "yes":
        return "Hold", "Xác minh phiên bản và phạm vi của phát hiện."
    valid_boxes = (d["severeBoxes"] + d["majorBoxes"] + d["minorBoxes"] <= d["boxes"]
                   and max(d["pendingBoxes"], d["minPart"], d["traps"]) <= d["boxes"])
    findings = d["severeE5"] + d["majorE5"]
    valid_frames = (d["planned"] <= d["lotFrames"] and d["scanned"] <= d["planned"]
                    and d["e5Frames"] <= min(d["scanned"], findings)
                    and (findings == 0 or d["e5Frames"] > 0)
                    and (d["scanned"] > 0 or d["pendingE5"] == 0))
    if (valid_boxes and d["severeBoxes"] > 0) or (valid_frames and d["severeE5"] > 0):
        return "Rework", "Đã xác minh lỗi nặng trong phạm vi."
    if not valid_boxes or not valid_frames or d["logs"] != "yes":
        return "Hold", "Sửa số liệu hoặc nhật ký rồi kiểm lại."
    if d["boxes"] < 60 or d["minPart"] < 10 or d["traps"] < 6 or d["coverage"] != "yes":
        return "Hold", "Chưa đủ hạn ngạch mẫu cuboid."
    if 20 * d["majorBoxes"] > d["boxes"]:
        return "Rework", "Tỷ lệ lỗi chính trong mẫu cuboid vượt 5%."
    if d["planned"] == 0 or d["scanned"] < d["planned"] or d["frameCoverage"] != "yes":
        return "Hold", "Chưa quét đủ frame theo danh sách và phần việc."
    if d["pendingBoxes"] > 0 or d["pendingE5"] > 0:
        return "Hold", "Có ca chờ phân xử."
    return "Release", "Đủ mẫu và độ phủ, không có lỗi nặng hoặc ca chờ, tỷ lệ lỗi chính trong mẫu ≤5%."


def wilson(k, n, z=1.96):
    if not n:
        return (0.0, 0.0)
    p, d = k / n, 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def pct(x):
    return f"{100 * x:.1f}".replace(".", ",") + "%"


def cmd_summary(a):
    sched = read_schedule(a.schedule)
    lot_frames = {f for fs in sched.values() for f in fs}
    traps = set(a.trap_frames.split()) if a.trap_frames else set()
    problems = []
    with open(a.qc5, newline="", encoding="utf-8-sig") as h:
        qc = list(csv.DictReader(h))
    with open(a.frames, newline="", encoding="utf-8-sig") as h:
        fr = list(csv.DictReader(h))

    # kiểm phạm vi + đủ thông tin
    seen = set()
    for r in qc:
        k = (r["frame"], r["box_id"])
        if k in seen:
            problems.append(f"{r['qc_id']}: hộp trùng {k}")
        seen.add(k)
        if r["frame"] not in set(sched.get(r["lat"], [])):
            problems.append(f"{r['qc_id']}: {r['frame']} không thuộc {r['lat']}")
        if r["dung_sai"] not in ("dat", "khong_dat"):
            problems.append(f"{r['qc_id']}: chưa điền dung_sai (dat/khong_dat)")
        if r["ma_loi"] and (r["muc"] not in ("nang", "chinh", "nhe") or not r["ghi_chu"].strip()):
            problems.append(f"{r['qc_id']}: có ma_loi nhưng thiếu muc hoặc bằng chứng")
        if r["dung_sai"] == "khong_dat" and not r["ma_loi"]:
            problems.append(f"{r['qc_id']}: khong_dat nhưng chưa có ma_loi")
    for r in fr:
        if r["frame"] not in set(sched.get(r["lat"], [])):
            problems.append(f"frames: {r['frame']} không thuộc {r['lat']}")
        if r["trang_thai"] not in ("chua_quet", "khong_phat_hien", "xac_minh", "cho_phan_xu"):
            problems.append(f"frames {r['frame']}: trang_thai '{r['trang_thai']}' không hợp lệ")
        if r["trang_thai"] in ("xac_minh", "cho_phan_xu") and (not r["finding_id"] or not r["bang_chung"].strip()):
            problems.append(f"frames {r['frame']}: phát hiện thiếu finding_id hoặc bang_chung")
        if r["trang_thai"] != "chua_quet" and not r["nguoi_kiem"].strip():
            problems.append(f"frames {r['frame']}: thiếu nguoi_kiem")

    by_part = Counter(r["lat"] for r in qc)
    sev = sum(r["muc"] == "nang" and bool(r["ma_loi"]) for r in qc)
    maj = sum(r["muc"] == "chinh" and bool(r["ma_loi"]) for r in qc)
    mino = sum(r["muc"] == "nhe" and bool(r["ma_loi"]) for r in qc)
    pend = sum(r["ambiguous_pending"].strip().lower() == "yes" for r in qc)
    pool_heavy, pool_far = a.lot_heavy, a.lot_far
    has_heavy = any(r["class"] in ("Truck", "Bus") for r in qc)
    has_far = any(float(r["dist_m"] or 0) > 30 for r in qc)
    coverage = (has_heavy or not pool_heavy) and (has_far or not pool_far)

    planned = sorted({(r["lat"], r["frame"]) for r in fr})
    scanned = sorted({(r["lat"], r["frame"]) for r in fr if r["trang_thai"] != "chua_quet"})
    e5 = [r for r in fr if r["ma_loi"] == "E5" and r["trang_thai"] == "xac_minh"]
    e5_frames = {r["frame"] for r in e5}
    d = {
        "scope": "yes" if a.scope_ok else "no",
        "lotFrames": len(lot_frames), "boxes": len(qc),
        "severeBoxes": sev, "majorBoxes": maj, "minorBoxes": mino, "pendingBoxes": pend,
        "minPart": min((by_part.get(p, 0) for p in sched), default=0),
        "traps": sum(r["frame"] in traps for r in qc),
        "coverage": "yes" if coverage else "no",
        "planned": len(planned), "scanned": len(scanned), "e5Frames": len(e5_frames),
        "severeE5": sum(r["muc"] == "nang" for r in e5), "majorE5": sum(r["muc"] == "chinh" for r in e5),
        "pendingE5": sum(r["trang_thai"] == "cho_phan_xu" for r in fr),
        "frameCoverage": "yes" if {p for p, _ in planned} >= set(sched) else "no",
        "logs": "no" if problems else "yes",
    }
    status, reason = decide(d)
    lo, hi = wilson(maj, len(qc))
    rate = pct(maj / len(qc)) if qc else "chưa có mẫu"
    meta_p = ROOT / "local" / "qc5_sample_meta.txt"
    meta = meta_p.read_text(encoding="utf-8").strip() if meta_p.exists() else "seed=?; xem lệnh sample"

    lines = [
        "# Quyết định QC 5 · Nhóm CR7 · Day 24", "",
        f"**Quyết định: {status}** — {reason}", "",
        "## Lô đã khóa", "",
        "| Mục | Giá trị |", "| --- | --- |",
        f"| Lô | CR7 · L1–L{len(sched)} · {len(lot_frames)} frame |",
        f"| Bộ snapshot v1 | {meta} |",
        f"| Guideline | {a.guideline} |",
        f"| Đã đối chiếu phiên bản và phạm vi | {'Có' if a.scope_ok else 'Chưa'} |",
        f"| Người ký | {a.signer} · {dt.datetime.now().strftime('%Y-%m-%d %H:%M')} |", "",
        "## Mẫu cuboid (`qc5.csv`)", "",
        "| Chỉ số | Số |", "| --- | --- |",
        f"| Cuboid duy nhất đã kiểm | {len(qc)} |",
        f"| Mỗi phần việc | {', '.join(f'{p}: {by_part.get(p, 0)}' for p in sorted(sched))} (ít nhất {d['minPart']}) |",
        f"| Ở frame khó | {d['traps']} / cần ≥ 6 |",
        f"| Truck/Bus trong mẫu · dải >30–50 m | {sum(r['class'] in ('Truck','Bus') for r in qc)} · {sum(float(r['dist_m'] or 0) > 30 for r in qc)} |",
        f"| Lỗi nặng / chính / nhẹ | {sev} / {maj} / {mino} |",
        f"| Tỷ lệ lỗi chính | {maj}/{len(qc)} = {rate} (Wilson 95%: {pct(lo)}–{pct(hi)}) |",
        f"| Cuboid chờ phân xử | {pend} |", "",
        "## Quét frame (`qc5-frames.csv`)", "",
        "| Chỉ số | Số |", "| --- | --- |",
        f"| Frame trong danh sách / đã quét | {len(planned)} / {len(scanned)} |",
        f"| Frame có E5 xác minh / frame đã quét | {len(e5_frames)}/{len(scanned)} |",
        f"| E5 nặng (≤ 30 m) / E5 chính (>30–50 m) | {d['severeE5']} / {d['majorE5']} |",
        f"| Phát hiện chờ phân xử | {d['pendingE5']} |",
        f"| Danh sách phủ mọi phần việc | {'Có' if d['frameCoverage'] == 'yes' else 'Chưa'} |", "",
        "## Căn cứ (luật mục 8.5, áp theo thứ tự)", "",
        f"1. Phạm vi: {'đã đối chiếu' if a.scope_ok else 'chưa đối chiếu → Hold'}.",
        f"2. Lỗi nặng trong mẫu: {sev}; E5 nặng xác minh khi quét: {d['severeE5']}.",
        f"3. Số liệu/nhật ký: {'đủ, khớp phạm vi' if not problems else f'{len(problems)} vấn đề (liệt kê dưới)'}.",
        f"4. Hạn ngạch: {len(qc)}/60 hộp, ít nhất {d['minPart']}/10 mỗi phần việc, {d['traps']}/6 ở frame khó, Truck/Bus và dải xa: {'đủ' if coverage else 'thiếu'}.",
        f"5. Lỗi chính {maj}/{len(qc)} = {rate} so với ngưỡng 5% (3/60 đạt, 4/60 Rework).",
        f"6. Quét {len(scanned)}/{len(planned)} frame; chờ phân xử: {pend} hộp, {d['pendingE5']} phát hiện.", "",
        "Lưu ý thống kê: với khoảng 60 mẫu, khoảng tin cậy Wilson 95% của tỷ lệ lỗi chính rộng vài điểm phần trăm; "
        "ranh giới 3/60 hay 4/60 là quy ước của lab, không phải bằng chứng chắc chắn lô ≤ 5%.", "",
    ]
    if problems:
        lines += ["## Vấn đề cần sửa trước khi ký", ""] + [f"- {p}" for p in problems] + [""]
    errs = [r for r in qc if r["ma_loi"]]
    if errs:
        lines += ["## Lỗi tìm thấy trong mẫu", "", "| qc_id | Phần việc | Frame | Hộp | Mã | Mức | Bằng chứng |",
                  "| --- | --- | --- | --- | --- | --- | --- |"]
        lines += [f"| {r['qc_id']} | {r['lat']} | {r['frame']} | {r['box_id']} | {r['ma_loi']} | {r['muc']} | {r['ghi_chu']} |"
                  for r in errs] + [""]
    found = [r for r in fr if r["trang_thai"] in ("xac_minh", "cho_phan_xu")]
    if found:
        lines += ["## Phát hiện khi quét frame", "", "| Phần việc | Frame | ID | Trạng thái | Mã | Mức | Bằng chứng |",
                  "| --- | --- | --- | --- | --- | --- | --- |"]
        lines += [f"| {r['lat']} | {r['frame']} | {r['finding_id']} | {r['trang_thai']} | {r['ma_loi']} | {r['muc']} | {r['bang_chung']} |"
                  for r in found] + [""]
    lines += ["## Việc tiếp theo", "", a.next_steps or "_điền: ai sửa gì, hạn nào; nếu Rework thì sửa và lấy mẫu lại_", ""]
    a.out.write_text("\n".join(lines), encoding="utf-8")
    print(f"{status}: {reason}")
    print(f"Lỗi chính {maj}/{len(qc)} = {rate}; E5 frame {len(e5_frames)}/{len(scanned)}; vấn đề phiếu: {len(problems)}")
    for p in problems[:15]:
        print("  -", p)
    print(f"-> {a.out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--schedule", type=Path, default=OUT / "schedule.csv")
    ap.add_argument("--snapshots", type=Path, default=OUT / "snapshots")
    ap.add_argument("--round", type=int, default=2)
    ap.add_argument("--stage", default="K2")
    ap.add_argument("--trap-frames", default="", help='frame khó coach chỉ định, ví dụ "s01f23 s03f46"')
    ap.add_argument("--force", action="store_true")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("sample")
    s.add_argument("--seed", type=int, required=True)
    s.add_argument("--n", type=int, default=60)
    s.add_argument("--min-per-part", type=int, default=10)
    s.add_argument("--min-traps", type=int, default=6)
    s.add_argument("--min-heavy", type=int, default=1)
    s.add_argument("--far-per-part", type=int, default=2)
    s.add_argument("--out", type=Path, default=OUT / "qc5.csv")
    s.set_defaults(fn=cmd_sample)

    f = sub.add_parser("frames")
    f.add_argument("--seed", type=int, required=True)
    f.add_argument("--per-part", type=int, default=1)
    f.add_argument("--data-vf", type=Path)
    f.add_argument("--max-hints", type=int, default=8)
    f.add_argument("--out", type=Path, default=OUT / "qc5-frames.csv")
    f.set_defaults(fn=cmd_frames)

    m = sub.add_parser("summary")
    m.add_argument("--qc5", type=Path, default=OUT / "qc5.csv")
    m.add_argument("--frames", type=Path, default=OUT / "qc5-frames.csv")
    m.add_argument("--scope-ok", action="store_true", help="đã đối chiếu phiên bản/phạm vi lô")
    m.add_argument("--lot-heavy", type=int, default=1, help="lô có Truck/Bus không (1/0)")
    m.add_argument("--lot-far", type=int, default=1, help="lô có hộp >30-50 m không (1/0)")
    m.add_argument("--guideline", default="guideline_v1.md")
    m.add_argument("--signer", default="LONG (QA lead)")
    m.add_argument("--next-steps", default="")
    m.add_argument("--out", type=Path, default=OUT / "decision.md")
    m.set_defaults(fn=cmd_summary)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
