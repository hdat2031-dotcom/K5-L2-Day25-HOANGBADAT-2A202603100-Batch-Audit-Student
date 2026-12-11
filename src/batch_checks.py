"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0
MIN_CLASS_N = 5
MIN_MAJOR_CLASS_N = 15
TYPICAL_CAR = (4.42, 1.80, 1.55)
BASE_DIFF_THRESH = 0.25
SIZE_IN_TABLE_THRESH = 0.35
XY_SHIFT_THRESH = 0.30
XY_PTS_GAIN_THRESH = 0.30
YAW_FLIP_DEG = 135.0
YAW_SAME_DEG = 45.0
YAW_NEIGHBOR_RADIUS = 8.0
YAW_FLIP_RATE_THRESH = 0.55
E6_RATE_THRESH = 0.50


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


def angle_diff_deg(a, b):
    """Smallest angular difference between two yaw angles (radians), in degrees [0, 180]."""
    return math.degrees(abs((a - b + math.pi) % math.tau - math.pi))


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    """Median box base per class against REF_BASE and ground_z around each box."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < MIN_CLASS_N:
            continue
        values = [base(b) for b in group]
        median = round(statistics.median(values), 3)
        diff_ref = round(median - ref, 3)
        ground_deltas = [base(b) - gz for b in group if (gz := ctx.ground_z(b)) is not None]
        key = cls.lower()
        evidence[f"median_base_{key}"] = median
        evidence[f"n_{key}"] = len(values)
        if ground_deltas:
            med_dz_ground = round(statistics.median(ground_deltas), 3)
            e2_rate = round(sum(abs(d) > 0.3 for d in ground_deltas) / len(ground_deltas), 3)
            evidence[f"median_dz_ground_{key}"] = med_dz_ground
            evidence[f"e2_rate_{key}"] = e2_rate
        if len(ground_deltas) >= MIN_CLASS_N:
            expected_offset = max(0.0, ref - (-1.70))
            ground_excess = med_dz_ground - expected_offset
            triggered = (
                abs(diff_ref) > BASE_DIFF_THRESH
                and abs(ground_excess) > BASE_DIFF_THRESH
                and diff_ref * ground_excess > 0
            )
        else:
            ground_excess = None
            triggered = abs(diff_ref) > BASE_DIFF_THRESH
        if triggered:
            flag = True
            evidence[f"ref_{key}"] = ref
            evidence[f"suggested_dz_{key}"] = (
                round(-ground_excess, 3) if ground_excess is not None else round(-diff_ref, 3)
            )
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """Median l/w/h, Table 4.3 in-range rate, and E3 rate per class."""
    evidence, flag = {}, False
    for cls, bounds in SIZES.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < MIN_CLASS_N:
            continue
        med = {k: round(statistics.median(b[k] for b in group), 3) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", bounds)) for b in group)
        in_table_rate = round(inside / len(group), 3)
        e3_rate = round(sum(bool(rule_size(b, ctx)) for b in group) / len(group), 3)
        med_outside = any(not (low <= med[k] <= high) for k, (low, high) in zip("lwh", bounds))
        key = cls.lower()
        evidence[f"n_{key}"] = len(group)
        evidence[f"median_lwh_{key}"] = [med["l"], med["w"], med["h"]]
        evidence[f"in_table_rate_{key}"] = in_table_rate
        evidence[f"e3_rate_{key}"] = e3_rate
        if (len(group) >= MIN_MAJOR_CLASS_N and (in_table_rate < SIZE_IN_TABLE_THRESH or med_outside or e3_rate >= 0.35)) or (e3_rate >= 0.40):
            flag = True
            if cls == "Car":
                evidence["suggested_scale_car_vs_typical"] = [
                    round(t / med[k], 3) for t, k in zip(TYPICAL_CAR, "lwh")
                ]
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_xy(lot, ctx):
    """Grid search horizontal (dx, dy) shift maximizing enclosed LiDAR points per major class."""
    evidence, flag = {}, False
    shifts = [round(-0.6 + 0.1 * i, 1) for i in range(13)]
    for cls in SIZES:
        group = [b for b in lot if b["label"] == cls]
        if len(group) < MIN_MAJOR_CLASS_N:
            continue
        local = []
        for b in group:
            pts = ctx.points(b["frame"])
            m = (
                (np.abs(pts[:, 0] - b["x"]) <= b["l"] / 2 + 1.2)
                & (np.abs(pts[:, 1] - b["y"]) <= b["l"] / 2 + 1.2)
                & (np.abs(pts[:, 2] - b["z"]) <= b["h"] / 2)
            )
            sub = pts[m, :2]
            if len(sub):
                local.append((b, sub, math.cos(b["yaw"]), math.sin(b["yaw"])))
        base_pts = 0
        best = (-1, 0.0, 0.0)
        for dx in shifts:
            for dy in shifts:
                tot = 0
                for b, sub, c, s in local:
                    rx = sub[:, 0] - (b["x"] + dx)
                    ry = sub[:, 1] - (b["y"] + dy)
                    u = np.abs(c * rx + s * ry)
                    v = np.abs(-s * rx + c * ry)
                    tot += int(np.count_nonzero((u <= b["l"] / 2) & (v <= b["w"] / 2)))
                if dx == 0.0 and dy == 0.0:
                    base_pts = tot
                if tot > best[0]:
                    best = (tot, dx, dy)
        best_pts, best_dx, best_dy = best
        pts_gain_pct = round((best_pts - base_pts) / max(base_pts, 1), 3)
        shift = round(math.hypot(best_dx, best_dy), 3)
        key = cls.lower()
        evidence[f"n_{key}"] = len(group)
        evidence[f"base_pts_{key}"] = base_pts
        evidence[f"best_pts_{key}"] = best_pts
        evidence[f"pts_gain_pct_{key}"] = pts_gain_pct
        evidence[f"best_dx_{key}"] = best_dx
        evidence[f"best_dy_{key}"] = best_dy
        evidence[f"shift_xy_{key}"] = shift
        if base_pts >= 500 and shift >= XY_SHIFT_THRESH and pts_gain_pct >= XY_PTS_GAIN_THRESH:
            flag = True
            evidence[f"suggested_dx_{key}"] = best_dx
            evidence[f"suggested_dy_{key}"] = best_dy
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """Share of parallel Cyclists flipped > 135 deg relative to nearest Car within 8 m (needs camera check)."""
    total_pairs = 0
    parallel_diffs, flipped_refs = [], []
    for b in lot:
        if b["label"] != "Cyclist":
            continue
        cars = [n for n in ctx.neighbors(b, YAW_NEIGHBOR_RADIUS) if n["label"] == "Car"]
        if not cars:
            continue
        nearest = min(cars, key=lambda c: math.hypot(c["x"] - b["x"], c["y"] - b["y"]))
        diff = angle_diff_deg(b["yaw"], nearest["yaw"])
        total_pairs += 1
        if diff < YAW_SAME_DEG or diff > YAW_FLIP_DEG:
            parallel_diffs.append(diff)
            if diff > YAW_FLIP_DEG:
                flipped_refs.append(f"{b['frame']}:{b['box_id']}")
    evidence, flag = {}, False
    if len(parallel_diffs) >= MIN_CLASS_N:
        rate = round(len(flipped_refs) / len(parallel_diffs), 3)
        evidence["total_pairs_8m"] = total_pairs
        evidence["parallel_pairs_8m"] = len(parallel_diffs)
        evidence["flipped_cyclist"] = len(flipped_refs)
        evidence["flipped_rate_parallel"] = rate
        if rate >= YAW_FLIP_RATE_THRESH:
            flag = True
            evidence["sample_boxes_for_camera_check"] = flipped_refs[:6]
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def batch_rule_empty_boxes(lot, ctx):
    """Flag lots with high E6 empty-box rate when not dominated by ground-height shift."""
    evidence, flag = {}, False
    for cls in SIZES:
        group = [b for b in lot if b["label"] == cls]
        if len(group) < MIN_CLASS_N:
            continue
        e6_rate = round(sum(bool(rule_points(b, ctx)) for b in group) / len(group), 3)
        ground_deltas = [base(b) - gz for b in group if (gz := ctx.ground_z(b)) is not None]
        e2_rate = sum(abs(d) > 0.3 for d in ground_deltas) / len(ground_deltas) if ground_deltas else 0.0
        key = cls.lower()
        evidence[f"n_{key}"] = len(group)
        evidence[f"e6_rate_{key}"] = e6_rate
        if e6_rate >= E6_RATE_THRESH and e2_rate < 0.50:
            flag = True
    return {"flag": flag, "type": "L-OTHER" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    by_code = {}
    for lot_name, frame, box_id, cls, code, _ in flags:
        by_code.setdefault((lot_name, cls, code), set()).add((frame, box_id))
    print("\nlot | class | n | E2% | E3% | E6%")
    for row in table:
        lot_name, cls, n = row[0], row[1], row[2]
        rates = [f"{100 * len(by_code.get((lot_name, cls, c), ())) / n:.1f}%" for c in ("E2", "E3", "E6")]
        print(" | ".join((lot_name, cls, str(n), *rates)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
