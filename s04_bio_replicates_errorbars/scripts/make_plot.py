#!/usr/bin/env python3
"""S04: Biological Replicates Aggregation, Error Bars & English Caption (make_plot.py <raw.csv> <design.json> <out_dir>)."""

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

plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.sans-serif"] = ["Arial", "DejaVu Sans", "sans-serif"]
plt.rcParams["axes.unicode_minus"] = False


def t_crit_95(df: int) -> float:
    table = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228}
    return table.get(df, 1.96 if df >= 30 else 2.1)


def main() -> int:
    parser = argparse.ArgumentParser(description="Aggregate technical replicates to biological subjects and plot error bars.")
    parser.add_argument("raw_csv", help="Raw experimental CSV")
    parser.add_argument("design_json", help="Experimental design JSON")
    parser.add_argument("out_dir", help="Output directory")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    design = json.loads(Path(args.design_json).read_text(encoding="utf-8-sig"))

    c_grp = str(design.get("group_col") or "group")
    c_subj = str(design.get("subject_col") or design.get("bio_id_col") or "subject_id")
    c_val = str(design.get("value_col") or "value")
    groups = list(design.get("groups") or [])
    paired = bool(design.get("paired", False))
    err_type = str(design.get("error_bar") or "SD").strip().upper()
    scale = str(design.get("scale") or "linear").strip().lower()
    ylabel = str(design.get("ylabel") or "Measured Value")
    title = str(design.get("title") or "Biological Replicate Summary")

    with Path(args.raw_csv).open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    if not groups:
        seen = []
        for r in rows:
            g = str(r.get(c_grp, "")).strip()
            if g and g not in seen:
                seen.append(g)
        groups = seen

    # 1. Aggregate technical replicates per (group, subject_id)
    subj_tech: dict[tuple[str, str], list[float]] = {}
    for r in rows:
        g = str(r.get(c_grp, "")).strip()
        s = str(r.get(c_subj, "")).strip()
        if g not in groups or not s:
            continue
        try:
            v = float(str(r.get(c_val, "")).strip())
        except ValueError:
            continue
        if not math.isfinite(v):
            continue
        if "log" in scale and v <= 0:
            continue
        val_use = math.log10(v) if "log" in scale else v
        subj_tech.setdefault((g, s), []).append(val_use)

    subj_agg: dict[str, dict[str, float]] = {g: {} for g in groups}
    for (g, s), vals in subj_tech.items():
        subj_agg[g][s] = float(np.mean(vals))

    # 2. Paired complete-case filtering
    excluded_subjects: list[str] = []
    if paired and len(groups) >= 2:
        all_subjs = sorted({s for g in groups for s in subj_agg[g].keys()})
        complete = {s for s in all_subjs if all(s in subj_agg[g] for g in groups)}
        excluded_subjects = [s for s in all_subjs if s not in complete]
        for g in groups:
            subj_agg[g] = {s: v for s, v in subj_agg[g].items() if s in complete}

    # 3. Compute group statistics
    stats: list[dict[str, Any]] = []
    for g in groups:
        vals = list(subj_agg[g].values())
        n = len(vals)
        if n == 0:
            stats.append({"group": g, "n": 0, "center": np.nan, "err_low": 0.0, "err_high": 0.0, "points": []})
            continue
        arr = np.array(vals, dtype=float)
        if err_type == "IQR":
            med = float(np.median(arr))
            q25, q75 = float(np.percentile(arr, 25)), float(np.percentile(arr, 75))
            c_disp = (10 ** med) if "log" in scale else med
            lo_disp = c_disp - ((10 ** q25) if "log" in scale else q25)
            hi_disp = ((10 ** q75) if "log" in scale else q75) - c_disp
        else:
            mu = float(np.mean(arr))
            sd = float(np.std(arr, ddof=1)) if n > 1 else 0.0
            if err_type == "SEM":
                e = sd / math.sqrt(n)
            elif err_type in ("CI95", "95% CI", "CI"):
                e = (sd / math.sqrt(n)) * t_crit_95(n - 1) if n > 1 else 0.0
            else:
                e = sd
            if "log" in scale:
                c_disp = 10 ** mu
                lo_disp = c_disp - (10 ** (mu - e))
                hi_disp = (10 ** (mu + e)) - c_disp
            else:
                c_disp, lo_disp, hi_disp = mu, e, e
        pts_disp = [(10 ** v if "log" in scale else v) for v in vals]
        stats.append({"group": g, "n": n, "center": c_disp, "err_low": lo_disp, "err_high": hi_disp, "points": pts_disp})

    # 4. Plot
    fig, ax = plt.subplots(figsize=(max(4.8, 1.8 * len(groups)), 4.6), dpi=200)
    xs = np.arange(len(groups))
    rng = np.random.default_rng(42)

    if paired and len(groups) >= 2:
        common_s = sorted(subj_agg[groups[0]].keys())
        for s in common_s:
            ys = [(10 ** subj_agg[g][s] if "log" in scale else subj_agg[g][s]) for g in groups]
            ax.plot(xs, ys, color="#94A3B8", linewidth=1.1, alpha=0.75, zorder=1)

    for i, st in enumerate(stats):
        pts = st["points"]
        if not pts:
            continue
        jx = np.full(len(pts), xs[i], dtype=float) if paired else (xs[i] + rng.uniform(-0.12, 0.12, size=len(pts)))
        ax.scatter(jx, pts, color="#64748B", s=34, alpha=0.85, zorder=2)
        ax.errorbar(xs[i], st["center"], yerr=[[st["err_low"]], [st["err_high"]]], fmt="o", color="#1D4ED8",
                    markersize=7.5, elinewidth=2.0, capsize=6, capthick=1.8, zorder=3)

    if "log" in scale:
        ax.set_yscale("log")
    ax.set_xticks(xs)
    ax.set_xticklabels([f"{st['group']}\n(n={st['n']})" for st in stats], fontsize=10, fontweight="bold")
    ax.set_ylabel(ylabel, fontsize=10.5, fontweight="bold")
    ax.set_title(title, fontsize=11.5, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()

    out_svg = out_dir / "figure.svg"
    out_png = out_dir / "figure.png"
    out_cap = out_dir / "caption.txt"
    fig.savefig(str(out_svg), format="svg")
    fig.savefig(str(out_png), format="png", dpi=600)
    plt.close(fig)

    center_name = "geometric mean" if "log" in scale else "arithmetic mean"
    if err_type == "IQR":
        center_name = "median"
    n_desc = ", ".join(f"{st['group']} (n = {st['n']})" for st in stats)
    pair_desc = f" Paired design with complete-case filtering ({len(excluded_subjects)} incomplete subject(s) excluded)." if paired else " Unpaired independent biological replicates."
    caption = (
        f"{title}. Technical replicates were first aggregated per biological subject prior to group-level summary. "
        f"Sample sizes represent independent biological replicates: {n_desc}.{pair_desc} "
        f"Data are presented on a {'log10' if 'log' in scale else 'linear'} scale as {center_name} ± {err_type} "
        f"(blue markers and error bars) overlaid with individual biological subject values (gray points)."
    )
    out_cap.write_text(caption + "\n", encoding="utf-8")

    res = {
        "skill": "bio-replicates-errorbar-skill",
        "challenge_id": "challenge-c4f793cd",
        "status": "completed",
        "artifacts": {"figure_svg": str(out_svg), "figure_png": str(out_png), "caption_txt": str(out_cap)},
        "metrics": {
            "scale": scale, "error_bar": err_type, "paired": paired,
            "excluded_incomplete_subjects": excluded_subjects,
            "group_n": {st["group"]: st["n"] for st in stats},
        },
        "limitations": [],
    }
    (out_dir / "result.json").write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, **res["metrics"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
