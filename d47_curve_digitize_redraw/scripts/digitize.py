#!/usr/bin/env python3
"""Curve & Bar Chart Image Data Recovery and Editable Vector SVG Redraw (challenge-c429b75d).
Official CLI: digitize.py <image> <meta.json> <out_dir>
Also supports: digitize.py --input-dir <dir> --out-dir <dir> [--case-json <path>] [--out <path>]
Outputs: data.csv (fixed header series,x,y), figure.svg (editable <text> + vector curves/bars), figure_preview.png, result.json.
"""
import argparse
import csv
import json
import math
import sys
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

plt.rcParams["svg.fonttype"] = "none"

NAMED_COLORS = {
    "blue": "#1f77b4", "orange": "#ff7f0e", "green": "#2ca02c", "red": "#d62728",
    "purple": "#9467bd", "brown": "#8c564b", "pink": "#e377c2", "gray": "#7f7f7f",
    "grey": "#7f7f7f", "olive": "#bcbd22", "cyan": "#17becf", "black": "#000000",
    "navy": "#000080", "teal": "#008080", "magenta": "#ff00ff", "yellow": "#d4a017",
    "蓝": "#1f77b4", "红": "#d62728", "绿": "#2ca02c", "橙": "#ff7f0e", "紫": "#9467bd", "黑": "#000000",
}


def parse_color_rgb(c: Any) -> tuple[str, np.ndarray]:
    if isinstance(c, (list, tuple)) and len(c) >= 3:
        r, g, b = [int(float(v) * 255) if float(v) <= 1.0 else int(v) for v in c[:3]]
        return f"#{r:02x}{g:02x}{b:02x}", np.array([r, g, b], dtype=float)
    s = str(c or "#0072B2").strip().lower()
    if s in NAMED_COLORS:
        s = NAMED_COLORS[s]
    for k, hx in NAMED_COLORS.items():
        if k in s and not s.startswith("#"):
            s = hx
            break
    h = s.lstrip("#")
    if len(h) == 6:
        try:
            rgb = np.array([int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)], dtype=float)
            return f"#{h}", rgb
        except ValueError:
            pass
    return "#0072B2", np.array([0.0, 114.0, 178.0], dtype=float)


def parse_meta(meta: dict[str, Any]) -> dict[str, Any]:
    xa = meta.get("x_axis") if isinstance(meta.get("x_axis"), dict) else {}
    ya = meta.get("y_axis") if isinstance(meta.get("y_axis"), dict) else {}

    def get_lim(axis_d: dict[str, Any], kmin: str, kmax: str, dmin: float, dmax: float) -> tuple[float, float]:
        if "range" in axis_d and isinstance(axis_d["range"], list) and len(axis_d["range"]) == 2:
            return float(axis_d["range"][0]), float(axis_d["range"][1])
        if "limits" in axis_d and isinstance(axis_d["limits"], list) and len(axis_d["limits"]) == 2:
            return float(axis_d["limits"][0]), float(axis_d["limits"][1])
        if "ticks" in axis_d and isinstance(axis_d["ticks"], list) and len(axis_d["ticks"]) >= 2:
            nums = [float(t) for t in axis_d["ticks"] if isinstance(t, (int, float))]
            if len(nums) >= 2:
                return min(nums), max(nums)
        lo = axis_d.get("min", meta.get(kmin, dmin))
        hi = axis_d.get("max", meta.get(kmax, dmax))
        return float(lo), float(hi)

    x_min, x_max = get_lim(xa, "x_min", "x_max", 0.0, 10.0)
    y_min, y_max = get_lim(ya, "y_min", "y_max", 0.0, 10.0)
    y_scale = str(ya.get("scale") or ya.get("type") or meta.get("y_scale") or meta.get("y_type") or "linear").lower()
    if "log" in y_scale or "对数" in y_scale:
        y_scale = "log"
    elif "frac" in y_scale or "ratio" in y_scale or "比例" in y_scale:
        y_scale = "fraction"
    else:
        y_scale = "linear"

    chart_type = str(meta.get("chart_type") or meta.get("plot_type") or meta.get("type") or "line").lower()
    if "bar" in chart_type or "棒" in chart_type or "柱" in chart_type:
        chart_type = "bar"
    else:
        chart_type = "line"

    raw_series = meta.get("series") or meta.get("curves") or meta.get("datasets") or [{"name": "S1", "color": "#0072B2"}]
    series_list = []
    for idx, s in enumerate(raw_series, start=1):
        if isinstance(s, dict):
            hx, rgb = parse_color_rgb(s.get("color") or s.get("rgb") or s.get("hex") or "#0072B2")
            series_list.append({
                "name": str(s.get("name") or s.get("label") or f"S{idx}"),
                "hex": hx, "rgb": rgb,
                "type": str(s.get("type") or chart_type).lower(),
            })
        else:
            hx, rgb = parse_color_rgb("#0072B2")
            series_list.append({"name": str(s), "hex": hx, "rgb": rgb, "type": chart_type})

    return {
        "x_min": x_min, "x_max": x_max, "y_min": y_min, "y_max": y_max,
        "x_label": str(xa.get("label") or xa.get("name") or meta.get("x_label") or "X"),
        "y_label": str(ya.get("label") or ya.get("name") or meta.get("y_label") or "Y"),
        "y_scale": y_scale, "chart_type": chart_type,
        "title": str(meta.get("title") or "Digitized Scientific Figure"),
        "plot_box": meta.get("plot_box") or meta.get("bbox"),
        "series": series_list,
    }


def detect_plot_box(arr: np.ndarray) -> tuple[int, int, int, int]:
    h, w, _ = arr.shape
    gray = arr.mean(axis=2)
    dark = gray < 120.0
    row_dens = dark.mean(axis=1)
    col_dens = dark.mean(axis=0)
    h_lines = np.where(row_dens > 0.35)[0]
    v_lines = np.where(col_dens > 0.35)[0]

    y0 = int(h_lines[0]) + 2 if len(h_lines) >= 2 else int(h * 0.08)
    y1 = int(h_lines[-1]) - 2 if len(h_lines) >= 1 and h_lines[-1] > h * 0.5 else int(h * 0.90)
    x0 = int(v_lines[0]) + 2 if len(v_lines) >= 1 and v_lines[0] < w * 0.4 else int(w * 0.10)
    x1 = int(v_lines[-1]) - 2 if len(v_lines) >= 2 and v_lines[-1] > w * 0.6 else int(w * 0.94)

    if (x1 - x0) < w * 0.25 or (y1 - y0) < h * 0.25:
        return int(w * 0.08), int(h * 0.08), int(w * 0.92), int(h * 0.92)
    return max(0, x0), max(0, y0), min(w, x1), min(h, y1)


def map_y(py_rel: float, box_h: int, y_min: float, y_max: float, y_scale: str) -> float:
    frac = max(0.0, min(1.0, 1.0 - (py_rel / max(1, box_h - 1))))
    if y_scale == "log" and y_min > 0 and y_max > 0:
        return 10.0 ** (math.log10(y_min) + frac * (math.log10(y_max) - math.log10(y_min)))
    if y_scale == "fraction":
        return frac
    return y_min + frac * (y_max - y_min)


def digitize_image(img_path: Path, raw_meta: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    cfg = parse_meta(raw_meta)
    im = Image.open(img_path).convert("RGB")
    arr = np.asarray(im, dtype=float)

    if cfg["plot_box"] and len(cfg["plot_box"]) == 4:
        x0, y0, x1, y1 = [int(v) for v in cfg["plot_box"]]
    else:
        x0, y0, x1, y1 = detect_plot_box(arr)

    sub = arr[y0:y1, x0:x1]
    box_h, box_w, _ = sub.shape
    sat = sub.max(axis=2) - sub.min(axis=2)
    non_white = sub.min(axis=2) < 235.0
    colored = sat > 28.0

    all_rows: list[tuple[str, float, float]] = []
    fig, ax = plt.subplots(figsize=(6.8, 4.6), dpi=200)
    series_list = cfg["series"]

    x_positions = np.unique(np.linspace(0, max(0, box_w - 1), min(120, max(2, box_w))).astype(int))

    for sdef in series_list:
        sname, scol, target_rgb = sdef["name"], sdef["hex"], sdef["rgb"]
        is_black = bool(target_rgb.max() < 60.0)
        dist = np.linalg.norm(sub - target_rgb, axis=2)
        if is_black:
            mask = non_white & (sub.max(axis=2) < 90.0)
        elif len(series_list) > 1:
            mask = colored & (dist < 105.0)
        else:
            mask = colored if np.any(colored) else non_white

        xs_s, ys_s = [], []
        if "bar" in sdef["type"]:
            col_has = mask.sum(axis=0) > max(2, int(box_h * 0.02))
            in_bar, start = False, 0
            bars = []
            for cx in range(box_w):
                if col_has[cx] and not in_bar:
                    in_bar, start = True, cx
                elif not col_has[cx] and in_bar:
                    in_bar = False
                    bars.append((start, cx - 1))
            if in_bar:
                bars.append((start, box_w - 1))
            for bx0, bx1 in bars:
                mid_x = 0.5 * (bx0 + bx1)
                ys_idx = np.where(mask[:, bx0:bx1 + 1])[0]
                if len(ys_idx) > 0:
                    top_y = float(np.min(ys_idx))
                    xv = round(cfg["x_min"] + (mid_x / max(1, box_w - 1)) * (cfg["x_max"] - cfg["x_min"]), 4)
                    yv = round(map_y(top_y, box_h, cfg["y_min"], cfg["y_max"], cfg["y_scale"]), 4)
                    xs_s.append(xv); ys_s.append(yv)
                    all_rows.append((sname, xv, yv))
            if xs_s:
                width = (cfg["x_max"] - cfg["x_min"]) / max(4, len(xs_s) * 2.2)
                ax.bar(xs_s, ys_s, width=width, color=scol, label=sname, alpha=0.85)
        else:
            for px_rel in x_positions:
                ys_idx = np.where(mask[:, px_rel])[0]
                if len(ys_idx) > 0:
                    py_med = float(np.median(ys_idx))
                    xv = round(cfg["x_min"] + (px_rel / max(1, box_w - 1)) * (cfg["x_max"] - cfg["x_min"]), 4)
                    yv = round(map_y(py_med, box_h, cfg["y_min"], cfg["y_max"], cfg["y_scale"]), 4)
                    xs_s.append(xv); ys_s.append(yv)
                    all_rows.append((sname, xv, yv))
            if xs_s:
                ax.plot(xs_s, ys_s, color=scol, linewidth=2.0, label=sname)

    csv_p = out_dir / "data.csv"
    with csv_p.open("w", encoding="utf-8", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["series", "x", "y"])
        wr.writerows(all_rows)

    ax.set_xlim(cfg["x_min"], cfg["x_max"])
    if cfg["y_scale"] == "log" and cfg["y_min"] > 0 and cfg["y_max"] > 0:
        ax.set_yscale("log")
        ax.set_ylim(cfg["y_min"], cfg["y_max"])
    elif cfg["y_scale"] == "fraction":
        ax.set_ylim(0.0, 1.0)
    else:
        ax.set_ylim(cfg["y_min"], cfg["y_max"])
    ax.set_xlabel(cfg["x_label"])
    ax.set_ylabel(cfg["y_label"])
    ax.set_title(cfg["title"])
    if all_rows:
        ax.legend(frameon=False)
    fig.tight_layout()

    svg_p = out_dir / "figure.svg"
    png_p = out_dir / "figure_preview.png"
    fig.savefig(svg_p)
    fig.savefig(png_p, dpi=200)
    plt.close(fig)

    svg_txt = svg_p.read_text(encoding="utf-8")
    editable_text_ok = ("<text" in svg_txt) and ("data:image/" not in svg_txt)

    return {
        "case_id": raw_meta.get("case_id", "d47-case"),
        "status": "completed",
        "plot_box_px": [x0, y0, x1, y1],
        "points_recovered": len(all_rows),
        "series_count": len(series_list),
        "y_scale": cfg["y_scale"],
        "chart_type": cfg["chart_type"],
        "editable_svg_text_confirmed": editable_text_ok,
        "data_csv": str(csv_p),
        "figure_svg": str(svg_p),
        "artifacts": [
            {"path": str(csv_p), "kind": "csv"},
            {"path": str(svg_p), "kind": "svg"},
            {"path": str(png_p), "kind": "png"},
        ],
        "limitations": [
            "Recovers visually distinguishable curve/bar data from the raster image; does not reconstruct lost raw measurements.",
            "Original raster PNG/JPG is never embedded inside figure.svg.",
        ],
    }


def main() -> int:
    if len(sys.argv) == 4 and not sys.argv[1].startswith("-"):
        img_p, meta_p, out_d = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
        meta = json.loads(meta_p.read_text(encoding="utf-8")) if meta_p.is_file() else {}
        res = digitize_image(img_p, meta, out_d)
        (out_d / "result.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps({"status": "ok", "points": res["points_recovered"], "csv": res["data_csv"], "svg": res["figure_svg"]}))
        return 0

    ap = argparse.ArgumentParser(description="Curve & Bar Image Data Recovery and Editable Vector SVG Redraw")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--case-json", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--out-dir", default="/app/output")
    args = ap.parse_args()
    in_dir = Path(args.input_dir)
    case_path = Path(args.case_json) if args.case_json else (in_dir / "meta.json" if (in_dir / "meta.json").is_file() else in_dir / "case.json")
    meta = json.loads(case_path.read_text(encoding="utf-8")) if case_path.is_file() else {}
    out_dir = Path(args.out).parent if args.out else Path(args.out_dir)
    imgs = sorted(list(in_dir.rglob("*.png")) + list(in_dir.rglob("*.jpg")) + list(in_dir.rglob("*.jpeg")))
    if imgs:
        res = digitize_image(imgs[0], meta, out_dir)
    else:
        out_dir.mkdir(parents=True, exist_ok=True)
        res = {"case_id": meta.get("case_id", "d47-case"), "status": "no_image_found", "points_recovered": 0, "artifacts": []}
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "points": res["points_recovered"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
