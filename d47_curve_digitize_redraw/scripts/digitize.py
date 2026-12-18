#!/usr/bin/env python3
"""Curve Image Data Recovery & Editable SVG Redraw (challenge-c429b75d)."""
import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
plt = matplotlib.pyplot if hasattr(matplotlib, "pyplot") else None
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

plt.rcParams["svg.fonttype"] = "none"


def digitize_image(img_path: Path, meta: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    im = Image.open(img_path).convert("RGB")
    arr = np.asarray(im, dtype=float)
    h, w, _ = arr.shape

    box = meta.get("plot_box") or [int(w * 0.1), int(h * 0.1), int(w * 0.9), int(h * 0.9)]
    x0, y0, x1, y1 = [int(v) for v in box]
    x_min, x_max = float(meta.get("x_min", 0.0)), float(meta.get("x_max", 10.0))
    y_min, y_max = float(meta.get("y_min", 0.0)), float(meta.get("y_max", 10.0))

    # Segment colored curve pixels (non-white and non-gray/black)
    sub = arr[y0:y1, x0:x1]
    sat = sub.max(axis=2) - sub.min(axis=2)
    mask = sat > 35.0

    xs_data, ys_data = [], []
    for px_rel in range(sub.shape[1]):
        ys_idx = np.where(mask[:, px_rel])[0]
        if len(ys_idx) > 0:
            py_mean = float(np.mean(ys_idx))
            x_val = x_min + (px_rel / max(1, sub.shape[1] - 1)) * (x_max - x_min)
            y_val = y_max - (py_mean / max(1, sub.shape[0] - 1)) * (y_max - y_min)
            xs_data.append(round(x_val, 4))
            ys_data.append(round(y_val, 4))

    csv_p = out_dir / "digitized_data.csv"
    with csv_p.open("w", encoding="utf-8", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["series", "x", "y"])
        for xv, yv in zip(xs_data, ys_data):
            wr.writerow(["S1", xv, yv])

    fig, ax = plt.subplots(figsize=(6.0, 4.2), dpi=200)
    if xs_data:
        ax.plot(xs_data, ys_data, color="#0072B2", linewidth=2.0, label="S1")
    ax.set_xlabel(meta.get("x_label", "X"))
    ax.set_ylabel(meta.get("y_label", "Y"))
    ax.set_title(meta.get("title", "Digitized Curve"))
    ax.legend(frameon=False)
    fig.tight_layout()
    svg_p = out_dir / "figure.svg"
    png_p = out_dir / "figure_preview.png"
    fig.savefig(svg_p)
    fig.savefig(png_p, dpi=200)
    plt.close(fig)

    return {
        "case_id": meta.get("case_id", "d47-case"),
        "status": "completed",
        "points_recovered": len(xs_data),
        "artifacts": [
            {"path": str(csv_p), "kind": "csv"},
            {"path": str(svg_p), "kind": "svg"},
            {"path": str(png_p), "kind": "png"},
        ],
    }


def main() -> int:
    if len(sys.argv) == 4 and not sys.argv[1].startswith("-"):
        img_p, meta_p, out_d = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
        meta = json.loads(meta_p.read_text(encoding="utf-8")) if meta_p.is_file() else {}
        res = digitize_image(img_p, meta, out_d)
        (out_d / "result.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps({"status": "ok", "points": res["points_recovered"]}))
        return 0

    ap = argparse.ArgumentParser(description="Curve Image Data Recovery & Editable SVG Redraw")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--case-json", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--out-dir", default="/app/output")
    args = ap.parse_args()
    in_dir = Path(args.input_dir)
    case_path = Path(args.case_json) if args.case_json else in_dir / "case.json"
    meta = json.loads(case_path.read_text(encoding="utf-8")) if case_path.is_file() else {}
    out_dir = Path(args.out).parent if args.out else Path(args.out_dir)
    imgs = sorted(list(in_dir.glob("*.png")) + list(in_dir.glob("*.jpg")))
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
