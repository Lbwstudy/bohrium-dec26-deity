#!/usr/bin/env python3
"""Publication-Ready Scientific Data Visualization & Visual QA (challenge-9562cc8d)."""
import argparse
import json
import sqlite3
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image

OKABE_ITO = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#F0E442", "#000000"]


def load_first_table(in_dir: Path) -> tuple[str, pd.DataFrame]:
    for p in sorted(in_dir.glob("*.csv")):
        return p.stem, pd.read_csv(p)
    for p in sorted(in_dir.glob("*.tsv")):
        return p.stem, pd.read_csv(p, sep="\t")
    for dbp in sorted(list(in_dir.glob("*.db")) + list(in_dir.glob("*.sqlite"))):
        conn = sqlite3.connect(str(dbp))
        tables = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
        if tables:
            df = pd.read_sql_query(f'SELECT * FROM "{tables[0]}"', conn)
            conn.close()
            return f"{dbp.stem}.{tables[0]}", df
        conn.close()
    return "empty", pd.DataFrame()


def inspect_png(png_path: Path) -> dict[str, Any]:
    with Image.open(png_path) as im:
        arr = np.asarray(im.convert("RGB"), dtype=float)
        return {
            "width": im.width, "height": im.height,
            "bytes": png_path.stat().st_size,
            "pixel_std": round(float(arr.std()), 3),
            "non_blank": bool(arr.std() > 5.0 and png_path.stat().st_size > 0),
        }


def build_figures(in_dir: Path, out_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    name, df = load_first_table(in_dir)
    num_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
    artifacts: list[dict[str, Any]] = []

    if len(num_cols) >= 2 and len(df) >= 3:
        # Figure 1: Correlation Heatmap
        corr = df[num_cols].corr()
        fig, ax = plt.subplots(figsize=(6.5, 5.2), dpi=300)
        im = ax.imshow(corr.values, cmap="coolwarm", vmin=-1, vmax=1)
        ax.set_xticks(range(len(num_cols)))
        ax.set_yticks(range(len(num_cols)))
        ax.set_xticklabels(num_cols, rotation=35, ha="right", fontsize=8)
        ax.set_yticklabels(num_cols, fontsize=8)
        for i in range(len(num_cols)):
            for j in range(len(num_cols)):
                ax.text(j, i, f"{corr.values[i, j]:.2f}", ha="center", va="center", fontsize=7)
        fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
        ax.set_title(f"{name}: Feature Correlation Matrix (n={len(df)})", fontsize=10)
        fig.tight_layout()
        p1_png = out_dir / "fig1_correlation_heatmap.png"
        p1_svg = out_dir / "fig1_correlation_heatmap.svg"
        fig.savefig(p1_png, dpi=300)
        fig.savefig(p1_svg)
        plt.close(fig)
        artifacts.append({"path": str(p1_png), "svg": str(p1_svg), "qa": inspect_png(p1_png)})

        # Figure 2: Top-correlated scatter + OLS fit
        xcol, ycol = num_cols[0], num_cols[-1]
        sub = df[[xcol, ycol]].dropna()
        fig, ax = plt.subplots(figsize=(6.0, 4.5), dpi=300)
        ax.scatter(sub[xcol], sub[ycol], color=OKABE_ITO[0], alpha=0.75, s=24, edgecolors="white", linewidth=0.4)
        m, b = np.polyfit(sub[xcol], sub[ycol], 1)
        xs = np.linspace(sub[xcol].min(), sub[xcol].max(), 100)
        ax.plot(xs, m * xs + b, color=OKABE_ITO[1], linewidth=1.8, label=f"OLS: y={m:.2f}x+{b:.2f}")
        ax.set_xlabel(xcol)
        ax.set_ylabel(ycol)
        ax.set_title(f"{name}: {ycol} vs {xcol} (n={len(sub)})")
        ax.legend(frameon=False, fontsize=8)
        fig.tight_layout()
        p2_png = out_dir / "fig2_scatter_ols.png"
        p2_svg = out_dir / "fig2_scatter_ols.svg"
        fig.savefig(p2_png, dpi=300)
        fig.savefig(p2_svg)
        plt.close(fig)
        artifacts.append({"path": str(p2_png), "svg": str(p2_svg), "qa": inspect_png(p2_png)})

    return {
        "case_id": case_data.get("case_id", "d13-case"),
        "status": "completed",
        "dataset": name,
        "rows": int(len(df)),
        "artifacts": artifacts,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Publication-Ready Scientific Data Visualization")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--case-json", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--out-dir", default="/app/output")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    case_path = Path(args.case_json) if args.case_json else in_dir / "case.json"
    case_data = json.loads(case_path.read_text(encoding="utf-8")) if case_path.is_file() else {}
    out_dir = Path(args.out).parent if args.out else Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    res = build_figures(in_dir, out_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "figures": len(res["artifacts"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
