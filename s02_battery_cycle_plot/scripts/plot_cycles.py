#!/usr/bin/env python3
"""S02: Battery Galvanostatic Charge-Discharge & Cycling Performance Plotter (plot_cycles.py <data.csv> <config.json> <out_dir>)."""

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
plt.rcParams["font.sans-serif"] = ["Arial", "DejaVu Sans", "Noto Sans CJK SC", "Microsoft YaHei", "sans-serif"]
plt.rcParams["axes.unicode_minus"] = False


def read_csv_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    for enc in ("utf-8-sig", "utf-8", "gbk", "gb18030"):
        try:
            with path.open("r", encoding=enc, newline="") as f:
                r = csv.DictReader(f)
                return list(r.fieldnames or []), list(r)
        except UnicodeDecodeError:
            continue
    raise ValueError(f"Cannot decode CSV: {path}")


def find_col(cols: list[str], candidates: list[str]) -> str | None:
    low = {c.lower().strip(): c for c in cols}
    for cand in candidates:
        if cand.lower() in low:
            return low[cand.lower()]
    for cand in candidates:
        for k, orig in low.items():
            if cand.lower() in k:
                return orig
    return None


def safe_float(v: Any) -> float | None:
    if v is None:
        return None
    s = str(v).strip()
    if not s or s.lower() in ("nan", "na", "null", "none", "-"):
        return None
    try:
        x = float(s)
        return x if math.isfinite(x) else None
    except ValueError:
        return None


def mass_in_grams(cfg: dict[str, Any]) -> float:
    m = safe_float(cfg.get("active_mass") or cfg.get("mass") or 1.0) or 1.0
    u = str(cfg.get("mass_unit") or cfg.get("active_mass_unit") or "mg").strip().lower()
    if u in ("mg", "milligram"):
        return m / 1000.0
    if u in ("ug", "µg", "microgram"):
        return m / 1e6
    return m


def cap_to_mah_g(val: float, cap_unit: str, mass_g: float) -> float:
    u = (cap_unit or "mAh").strip().lower()
    if "/g" in u or "mahg" in u:
        return val
    mah = val * 1000.0 if u == "ah" else val
    return mah / max(1e-9, mass_g)


def classify_step(step_str: str, current: float | None) -> str:
    s = (step_str or "").strip().lower()
    if any(k in s for k in ("rest", "ocv", "搁置", "静置")):
        return "rest"
    if any(k in s for k in ("dchg", "disch", "discharge", "放电")):
        return "discharge"
    if any(k in s for k in ("chg", "charge", "充电")):
        return "charge"
    if current is not None:
        if current > 1e-9:
            return "charge"
        if current < -1e-9:
            return "discharge"
    return "unknown"


def main() -> int:
    parser = argparse.ArgumentParser(description="Plot battery charge-discharge curves and cycling performance.")
    parser.add_argument("data_csv", help="Battery test CSV file")
    parser.add_argument("config_json", help="Plotting & calculation config JSON")
    parser.add_argument("out_dir", help="Output directory")
    args = parser.parse_args()

    csv_p, cfg_p, out_dir = Path(args.data_csv), Path(args.config_json), Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    cfg = json.loads(cfg_p.read_text(encoding="utf-8-sig"))
    cols, rows = read_csv_rows(csv_p)

    c_cyc = find_col(cols, ["cycle", "cycle_id", "cycle_index", "循环", "圈数"])
    c_step = find_col(cols, ["step", "state", "mode", "工步", "状态"])
    c_volt = find_col(cols, ["voltage", "volt", "potential", "ewe", "电压"])
    c_curr = find_col(cols, ["current", "curr", "i", "电流"])
    c_cap = find_col(cols, ["specific_capacity", "capacity", "cap", "容量"])
    c_chg = find_col(cols, ["charge_capacity", "q_chg", "充电容量"])
    c_dchg = find_col(cols, ["discharge_capacity", "q_dchg", "放电容量"])

    mass_g = mass_in_grams(cfg)
    cap_unit = str(cfg.get("capacity_unit") or "mAh")
    cap_type = str(cfg.get("capacity_type") or "discharge").strip().lower()
    ce_def = str(cfg.get("ce_definition") or "discharge/charge").strip().lower()
    base_cyc = int(cfg.get("retention_base_cycle") or cfg.get("baseline_cycle") or 1)
    target_cycles = [int(x) for x in (cfg.get("target_cycles") or [1, 2, 5, 10])]
    width_mm = float(cfg.get("figure_width_mm") or 180.0)
    fig_w_in = max(5.5, min(11.0, width_mm / 25.4))

    # Group by cycle & phase
    by_cyc: dict[int, dict[str, list[tuple[float, float]]]] = {}
    for r in rows:
        cyc_f = safe_float(r.get(c_cyc)) if c_cyc else None
        if cyc_f is None:
            continue
        cyc = int(round(cyc_f))
        v = safe_float(r.get(c_volt)) if c_volt else None
        curr = safe_float(r.get(c_curr)) if c_curr else None
        st = classify_step(r.get(c_step, "") if c_step else "", curr)
        if st == "rest":
            continue
        q_raw = None
        if st == "charge" and c_chg:
            q_raw = safe_float(r.get(c_chg))
        elif st == "discharge" and c_dchg:
            q_raw = safe_float(r.get(c_dchg))
        if q_raw is None and c_cap:
            q_raw = safe_float(r.get(c_cap))
        if v is None or q_raw is None or st not in ("charge", "discharge"):
            continue
        q_mah_g = cap_to_mah_g(abs(q_raw), cap_unit, mass_g)
        by_cyc.setdefault(cyc, {"charge": [], "discharge": []})[st].append((q_mah_g, v))

    all_cycs = sorted(by_cyc.keys())
    min_c, max_c = (all_cycs[0], all_cycs[-1]) if all_cycs else (1, 1)
    missing_cycles = [c for c in range(min_c, max_c + 1) if c not in by_cyc]

    cyc_nums, cap_vals, ce_vals = [], [], []
    for c in range(min_c, max_c + 1):
        if c not in by_cyc:
            cyc_nums.append(c)
            cap_vals.append(np.nan)
            ce_vals.append(np.nan)
            continue
        q_c = max((q for q, _ in by_cyc[c]["charge"]), default=np.nan)
        q_d = max((q for q, _ in by_cyc[c]["discharge"]), default=np.nan)
        q_main = q_d if cap_type == "discharge" else q_c
        if np.isfinite(q_c) and np.isfinite(q_d) and q_c > 0 and q_d > 0:
            ce = (q_c / q_d * 100.0) if "charge/discharge" in ce_def and not ce_def.startswith("discharge") else (q_d / q_c * 100.0)
        else:
            ce = np.nan
        cyc_nums.append(c)
        cap_vals.append(q_main)
        ce_vals.append(ce)

    base_cap = np.nan
    if base_cyc in cyc_nums:
        base_cap = cap_vals[cyc_nums.index(base_cyc)]
    valid_caps = [(c, v) for c, v in zip(cyc_nums, cap_vals) if np.isfinite(v)]
    ret_pct = (valid_caps[-1][1] / base_cap * 100.0) if (np.isfinite(base_cap) and base_cap > 0 and valid_caps) else None
    mean_ce = float(np.nanmean(ce_vals)) if any(np.isfinite(ce_vals)) else None

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(fig_w_in, fig_w_in * 0.46), dpi=200)
    palette = ["#1D4ED8", "#0F766E", "#D97706", "#BE185D", "#6D28D9"]
    for idx, tc in enumerate(target_cycles):
        if tc not in by_cyc:
            continue
        col = palette[idx % len(palette)]
        for st, ls in (("charge", "--"), ("discharge", "-")):
            pts = by_cyc[tc][st]
            if pts:
                qs, vs = zip(*pts)
                lbl = f"Cycle {tc}" if st == "discharge" else None
                ax1.plot(qs, vs, linestyle=ls, color=col, linewidth=1.8, label=lbl)
    ax1.set_xlabel("Specific Capacity (mAh g$^{-1}$)", fontsize=10, fontweight="bold")
    ax1.set_ylabel("Voltage (V)", fontsize=10, fontweight="bold")
    ax1.set_title("(a) Charge–Discharge Profiles", fontsize=11, fontweight="bold")
    ax1.grid(alpha=0.25)
    if ax1.get_legend_handles_labels()[0]:
        ax1.legend(frameon=False, fontsize=8.5)

    l1 = ax2.plot(cyc_nums, cap_vals, "o-", color="#1D4ED8", markersize=4.5, linewidth=1.8, label=f"{cap_type.title()} Capacity")
    ax2.set_xlabel("Cycle Number", fontsize=10, fontweight="bold")
    ax2.set_ylabel("Specific Capacity (mAh g$^{-1}$)", fontsize=10, fontweight="bold", color="#1D4ED8")
    ax2.tick_params(axis="y", labelcolor="#1D4ED8")
    ax2.grid(alpha=0.25)

    ax2_r = ax2.twinx()
    l2 = ax2_r.plot(cyc_nums, ce_vals, "s--", color="#DC2626", markersize=4.0, linewidth=1.5, label="Coulombic Efficiency")
    ax2_r.set_ylabel("Coulombic Efficiency (%)", fontsize=10, fontweight="bold", color="#DC2626")
    ax2_r.tick_params(axis="y", labelcolor="#DC2626")
    ax2_r.set_ylim(0, 112)
    ax2.set_title("(b) Cycling Stability & CE", fontsize=11, fontweight="bold")
    lines_all = l1 + l2
    ax2.legend(lines_all, [l.get_label() for l in lines_all], loc="lower right", frameon=True, fontsize=8.0)

    ann_parts = []
    if ret_pct is not None:
        ann_parts.append(f"Retention (vs C{base_cyc}): {ret_pct:.1f}%")
    if mean_ce is not None:
        ann_parts.append(f"Mean CE: {mean_ce:.1f}%")
    if ann_parts:
        ax2.text(0.03, 0.24, "\n".join(ann_parts), transform=ax2.transAxes, va="bottom", fontsize=8.5,
                 bbox=dict(boxstyle="round,pad=0.3", facecolor="#F8FAFC", edgecolor="#CBD5E1"))

    fig.tight_layout()
    out_svg = out_dir / "figure.svg"
    out_png = out_dir / "figure.png"
    fig.savefig(str(out_svg), format="svg")
    fig.savefig(str(out_png), format="png", dpi=300)
    plt.close(fig)

    res = {
        "skill": "battery-cycle-plotting-skill",
        "challenge_id": "challenge-c855eb23",
        "status": "completed",
        "artifacts": {"figure_svg": str(out_svg), "figure_png": str(out_png)},
        "metrics": {
            "active_mass_g": round(mass_g, 6),
            "valid_cycles": all_cycs,
            "missing_cycles": missing_cycles,
            "retention_base_cycle": base_cyc,
            "retention_pct": round(ret_pct, 2) if ret_pct is not None else None,
            "mean_ce_pct": round(mean_ce, 2) if mean_ce is not None else None,
        },
        "limitations": [f"Missing cycles left as gaps (never interpolated): {missing_cycles}"] if missing_cycles else [],
    }
    (out_dir / "result.json").write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, **res["metrics"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
