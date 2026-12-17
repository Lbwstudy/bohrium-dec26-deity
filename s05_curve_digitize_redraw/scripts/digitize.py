#!/usr/bin/env python3
"""S05: Digitize Curve/Bar Image & Redraw Editable Vector SVG (digitize.py <image> <meta.json> <out_dir>)."""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.sans-serif"] = ["Arial", "DejaVu Sans", "sans-serif"]
plt.rcParams["axes.unicode_minus"] = False


def hex_to_rgb(h: str) -> np.ndarray:
    s = (h or "#1D4ED8").strip().lstrip("#")
    if len(s) == 6:
        return np.array([int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)], dtype=float)
    return np.array([29.0, 78.0, 216.0])


def detect_plot_box(arr: np.ndarray, meta: dict[str, Any]) -> tuple[int, int, int, int]:
    """Detect (x_left, x_right, y_top, y_bottom) of the 2D plot frame."""
    if "plot_box" in meta and len(meta["plot_box"]) == 4:
        x0, x1, y0, y1 = [int(v) for v in meta["plot_box"]]
        return x0, x1, y0, y1
    H, W = arr.shape[:2]
    gray = np.mean(arr[:, :, :3], axis=2)
    dark = gray < 110.0
    col_sums = dark[int(H * 0.1):int(H * 0.9), :].sum(axis=0)
    row_sums = dark[:, int(W * 0.1):int(W * 0.9)].sum(axis=1)
    x_left = int(np.argmax(col_sums[:int(W * 0.4)]))
    y_bottom = int(int(H * 0.5) + np.argmax(row_sums[int(H * 0.5):]))
    # Right & top bounds
    right_cands = np.where(col_sums[int(W * 0.6):] > H * 0.35)[0]
    x_right = int(W * 0.6 + right_cands[-1]) if len(right_cands) else int(W * 0.94)
    top_cands = np.where(row_sums[:int(H * 0.35)] > W * 0.35)[0]
    y_top = int(top_cands[0]) if len(top_cands) else int(H * 0.08)
    if x_right <= x_left + 20:
        x_right = int(W * 0.94)
    if y_bottom <= y_top + 20:
        y_bottom = int(H * 0.88)
    return x_left, x_right, y_top, y_bottom


def px_to_y(py: float, y_top: int, y_bottom: int, ymin: float, ymax: float, y_scale: str) -> float:
    frac = np.clip((y_bottom - py) / max(1.0, float(y_bottom - y_top)), 0.0, 1.0)
    if "log" in y_scale and ymin > 0 and ymax > ymin:
        return float(10 ** (math.log10(ymin) + frac * (math.log10(ymax) - math.log10(ymin))))
    if "frac" in y_scale or "height" in y_scale:
        return float(frac)
    return float(ymin + frac * (ymax - ymin))


def main() -> int:
    parser = argparse.ArgumentParser(description="Digitize curve/bar image and redraw editable SVG.")
    parser.add_argument("image_path", help="Input PNG/JPG chart image")
    parser.add_argument("meta_json", help="Axis & series metadata JSON")
    parser.add_argument("out_dir", help="Output directory")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    meta = json.loads(Path(args.meta_json).read_text(encoding="utf-8-sig"))
    arr = np.asarray(Image.open(args.image_path).convert("RGB"), dtype=float)

    x_left, x_right, y_top, y_bottom = detect_plot_box(arr, meta)
    xmin = float(meta.get("x_min", 0.0))
    xmax = float(meta.get("x_max", 10.0))
    ymin = float(meta.get("y_min", 0.0))
    ymax = float(meta.get("y_max", 1.0))
    y_scale = str(meta.get("y_scale") or "linear").strip().lower()
    xlabel = str(meta.get("xlabel") or "X")
    ylabel = str(meta.get("ylabel") or "Y")
    title = str(meta.get("title") or "Digitized & Redrawn Figure")
    series_list = meta.get("series") or []

    roi = arr[y_top + 2:y_bottom - 1, x_left + 2:x_right - 1]
    recovered: dict[str, tuple[list[float], list[float], str, str]] = {}
    csv_rows: list[tuple[str, float, float]] = []

    for s in series_list:
        sname = str(s.get("name") or "Series")
        scol = str(s.get("color") or "#1D4ED8")
        ctype = str(s.get("chart_type") or "line").strip().lower()
        target_rgb = hex_to_rgb(scol)
        dist = np.linalg.norm(roi - target_rgb[None, None, :], axis=2)
        mask = dist < float(s.get("color_tol", 65.0))

        xs_val, ys_val = [], []
        if ctype == "bar":
            col_has = mask.sum(axis=0) > 3
            in_bar, start_c = False, 0
            for c in range(len(col_has) + 1):
                flag = col_has[c] if c < len(col_has) else False
                if flag and not in_bar:
                    in_bar, start_c = True, c
                elif not flag and in_bar:
                    in_bar = False
                    cx_px = x_left + 2 + (start_c + c - 1) / 2.0
                    ys_idx = np.where(mask[:, start_c:c])[0]
                    if len(ys_idx):
                        top_px = y_top + 2 + float(np.min(ys_idx))
                        xv = xmin + ((cx_px - x_left) / max(1.0, float(x_right - x_left))) * (xmax - xmin)
                        yv = px_to_y(top_px, y_top, y_bottom, ymin, ymax, y_scale)
                        xs_val.append(round(xv, 5))
                        ys_val.append(round(yv, 5))
        else:
            step = max(1, (x_right - x_left) // 160)
            for c in range(0, mask.shape[1], step):
                ys_idx = np.where(mask[:, c])[0]
                if len(ys_idx) == 0:
                    continue
                py = y_top + 2 + float(np.median(ys_idx))
                px = x_left + 2 + c
                xv = xmin + ((px - x_left) / max(1.0, float(x_right - x_left))) * (xmax - xmin)
                yv = px_to_y(py, y_top, y_bottom, ymin, ymax, y_scale)
                xs_val.append(round(xv, 5))
                ys_val.append(round(yv, 5))

        recovered[sname] = (xs_val, ys_val, scol, ctype)
        for xv, yv in zip(xs_val, ys_val):
            csv_rows.append((sname, xv, yv))

    out_csv = out_dir / "data.csv"
    with out_csv.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["series", "x", "y"])
        w.writerows(csv_rows)

    # Redraw true editable vector SVG
    fig, ax = plt.subplots(figsize=(6.4, 4.4), dpi=200)
    for sname, (xs_val, ys_val, scol, ctype) in recovered.items():
        if not xs_val:
            continue
        if ctype == "bar":
            bw = (xmax - xmin) / max(4, len(xs_val) * 2)
            ax.bar(xs_val, ys_val, width=bw, color=scol, label=sname, alpha=0.9)
        else:
            ax.plot(xs_val, ys_val, color=scol, linewidth=2.0, label=sname)
    ax.set_xlim(xmin, xmax)
    if "log" in y_scale and ymin > 0 and ymax > ymin:
        ax.set_yscale("log")
        ax.set_ylim(ymin, ymax)
    else:
        ax.set_ylim(ymin, ymax)
    ax.set_xlabel(xlabel, fontsize=10, fontweight="bold")
    ax.set_ylabel(ylabel, fontsize=10, fontweight="bold")
    ax.set_title(title, fontsize=11, fontweight="bold")
    ax.grid(alpha=0.25)
    if recovered:
        ax.legend(frameon=False, fontsize=9)
    fig.tight_layout()
    out_svg = out_dir / "figure.svg"
    fig.savefig(str(out_svg), format="svg")
    plt.close(fig)

    svg_txt = out_svg.read_text(encoding="utf-8")
    if "<image" in svg_txt.lower():
        raise RuntimeError("Forbidden embedded raster <image> detected in figure.svg!")

    res = {
        "skill": "curve-digitize-redraw-skill",
        "challenge_id": "challenge-c429b75d",
        "status": "completed",
        "artifacts": {"data_csv": str(out_csv), "figure_svg": str(out_svg)},
        "metrics": {
            "plot_box": [x_left, x_right, y_top, y_bottom],
            "total_points": len(csv_rows),
            "series_points": {k: len(v[0]) for k, v in recovered.items()},
            "embedded_raster_count": 0,
        },
        "limitations": ["Recovered data reflects visually distinguishable pixels rather than original raw instrument logs."],
    }
    (out_dir / "result.json").write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, **res["metrics"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
