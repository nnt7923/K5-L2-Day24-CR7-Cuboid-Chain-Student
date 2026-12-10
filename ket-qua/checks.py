"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    gap = box["z"] - box["h"] / 2 - ground
    if abs(gap) > 2.0:   # đáy cách mặt đường > 2 m là vô lý → ước lượng mặt đường sai, không kết luận
        return []
    if gap > 0.5:        # lơ lửng cao hơn 0,5 m: nhóm ghi là hộp ma (E6), không phải lệch đáy (E2)
        return ["E6"]
    return ["E2"] if abs(gap) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---- Luật nhóm CR7 (thêm 6 luật, tổng 9) ----------------------------------
VEHICLES = {"Car", "Truck", "Bus"}


def _corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    l, w = box["l"] / 2, box["w"] / 2
    return [(box["x"] + c * dx - s * dy, box["y"] + s * dx + c * dy)
            for dx, dy in ((l, w), (-l, w), (-l, -w), (l, -w))]


def _area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _clip(subject, clipper):
    """Sutherland–Hodgman: phần giao của hai đa giác lồi (cùng chiều ngược kim đồng hồ)."""
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        inp, out = out, []
        if not inp:
            break
        side = lambda px, py: (bx - ax) * (py - ay) - (by - ay) * (px - ax)
        for (px, py), (qx, qy) in zip(inp, inp[1:] + inp[:1]):
            sp, sq = side(px, py), side(qx, qy)
            if sq >= 0:
                if sp < 0:
                    t = sp / (sp - sq)
                    out.append((px + t * (qx - px), py + t * (qy - py)))
                out.append((qx, qy))
            elif sp >= 0:
                t = sp / (sp - sq)
                out.append((px + t * (qx - px), py + t * (qy - py)))
    return out


def bev_iou(a, b):
    pa, pb = _corners(a), _corners(b)
    inter = _area(_clip(pa, pb)) if len(_clip(pa, pb)) >= 3 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter
    return inter / union if union > 0 else 0.0


def _angle_diff(a, b, period=2 * math.pi):
    d = (a - b) % period
    return min(d, period - d)


def _object_points(box, ctx, lift=0.2):
    """Điểm trong hộp, bỏ lớp sát đáy để không lẫn mặt đường."""
    pts = ctx.points_in_box(box)
    return pts[pts[:, 2] > box["z"] - box["h"] / 2 + lift]


def rule_dup(box, ctx):
    # E6 hộp trùng: hai hộp cùng frame chồng nhau BEV-IoU > 0,3.
    return ["E6"] if any(bev_iou(box, other) > 0.3
                         for other in ctx.neighbors(box, box["l"] + 6)) else []


def rule_ghost(box, ctx):
    # E6 hộp ma trùng đất: có điểm nhưng gần như toàn bộ nằm trong lớp 0,3 m sát đáy.
    pts = ctx.points_in_box(box)
    if len(pts) < 5 or box["h"] < 1.0:
        return []
    bottom = box["z"] - box["h"] / 2
    return ["E6"] if float(np.percentile(pts[:, 2], 90)) - bottom < 0.3 else []


def rule_axis(box, ctx):
    # E1 lệch hướng: trục chính cụm điểm (PCA trên mặt BEV) lệch cạnh dài hộp > 30°.
    if box["cls"] not in VEHICLES:
        return []
    # Vùng tìm vuông (cạnh = l + 0,5 m) để kết quả không bị chính yaw của hộp kéo theo.
    side = box["l"] + 0.5
    pts = _object_points(dict(box, l=side, w=side), ctx)
    if len(pts) < 30:
        return []
    # Cụm lẫn vật khác (nhiều điểm hơn hẳn trong hộp) làm PCA nhiễu → không kết luận.
    if len(pts) > 1.25 * max(len(_object_points(box, ctx)), 1):
        return []
    xy = pts[:, :2] - pts[:, :2].mean(axis=0)
    vals, vecs = np.linalg.eigh(np.cov(xy.T))
    if vals[1] < 4.0 * max(vals[0], 1e-6):   # cụm quá tròn (chỉ thấy một góc) → không kết luận
        return []
    axis = math.atan2(vecs[1, 1], vecs[0, 1])
    return ["E1"] if _angle_diff(axis, box["yaw"], math.pi) > math.radians(30) else []


def rule_flip(box, ctx):
    # E1 ngược đầu: >= 2 xe cùng làn trong 15 m song song (lệch trục <= 20°) và đều ngược 180° với hộp này.
    if box["cls"] not in VEHICLES:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    same_lane = []
    for other in ctx.neighbors(box, 15):
        if other["cls"] not in VEHICLES:
            continue
        dx, dy = other["x"] - box["x"], other["y"] - box["y"]
        lateral = abs(-s * dx + c * dy)
        if lateral <= 2.0 and _angle_diff(other["yaw"], box["yaw"], math.pi) <= math.radians(20):
            same_lane.append(other)
    if len(same_lane) < 2:
        return []
    opposite = all(_angle_diff(o["yaw"], box["yaw"]) > math.radians(150) for o in same_lane)
    return ["E1"] if opposite else []


def rule_spill(box, ctx):
    # E7 lệch tâm / hộp hụt: nhiều điểm vật nằm ngay ngoài hộp (vành 0,5 m) so với bên trong.
    if box["cls"] not in VEHICLES:   # hộp Cyclist/Pedestrian hẹp: vành luôn bắt thêm người lái → cờ nhầm
        return []
    inside = _object_points(box, ctx)
    if len(inside) < 10:
        return []
    grown = dict(box, l=box["l"] + 1.0, w=box["w"] + 1.0)
    ring = len(_object_points(grown, ctx)) - len(inside)
    return ["E7"] if ring > 0.5 * len(inside) else []


def _cluster_extent(box, ctx):
    """(số điểm, dài dọc yaw, cao) của cụm điểm quanh hộp, bỏ lớp sát mặt đường; None nếu thiếu điểm."""
    ground = ctx.ground_z(box)
    big = dict(box, l=box["l"] + 1.0, w=box["w"] + 0.6, h=box["h"] + 1.5, z=box["z"] + 0.5)
    pts = ctx.points_in_box(big)
    if ground is None or len(pts) < 20:
        return None
    pts = pts[pts[:, 2] > ground + 0.25]
    if len(pts) < 20:
        return None
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    u = c * (pts[:, 0] - box["x"]) + s * (pts[:, 1] - box["y"])
    return len(pts), float(np.percentile(u, 95) - np.percentile(u, 5)), float(np.percentile(pts[:, 2], 97) - ground)


def rule_class(box, ctx):
    # E4 sai lớp theo R-CR7-5: Car mà cụm điểm cao > 2,1 m → nghi Truck;
    # Truck mà cụm điểm dài <= 5,3 m và cao <= 2,0 m → nghi Car.
    if box["cls"] not in {"Car", "Truck"}:
        return []
    ext = _cluster_extent(box, ctx)
    if ext is None:
        return []
    count, length, height = ext
    if box["cls"] == "Car":
        # Cụm thưa (< 100 điểm) dễ dính điểm của vật khác phía trên → không kết luận.
        return ["E4"] if height > 2.1 and count >= 100 else []
    return ["E4"] if length <= 5.3 and height <= 2.0 else []



def rule_top(box, ctx):
    # E3 theo ĐX-01 (R-CR7-4/6): sau khi chỉnh đáy, đỉnh hộp phải ôm cụm điểm, sai số chiều cao <= 15%.
    # Chỉ xét xe, cụm >= 150 điểm, và chỉ khi cụm CAO HƠN hộp (hộp thấp, đỉnh không ôm hết cụm).
    # Cụm thấp hơn hộp thường do xe bị che nên không kết luận. Ngưỡng 25% vì cụm lẫn nhiễu, không sát 15%.
    if box["cls"] not in {"Car", "Truck", "Bus"}:
        return []
    ext = _cluster_extent(box, ctx)
    if ext is None or ext[0] < 150:
        return []
    return ["E3"] if (ext[2] - box["h"]) / box["h"] > 0.25 else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
