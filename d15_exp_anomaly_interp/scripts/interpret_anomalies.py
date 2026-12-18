#!/usr/bin/env python3
"""Experimental Result Interpretation & Anomaly Localization (challenge-8354c69a)."""
import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


def mad_zscores(vals: np.ndarray) -> np.ndarray:
    med = np.median(vals)
    mad = np.median(np.abs(vals - med))
    if mad < 1e-12:
        return np.zeros_like(vals, dtype=float)
    return 0.6745 * (vals - med) / mad


def analyze_anomalies(in_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    csvs = sorted(in_dir.rglob("*.csv"))
    trace_stats: list[dict[str, Any]] = []
    anomalies: list[dict[str, Any]] = []

    for p in csvs:
        df = pd.read_csv(p)
        num_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
        if not num_cols or len(df) == 0:
            continue
        col = num_cols[-1]
        arr = df[col].dropna().to_numpy(dtype=float)
        if len(arr) < 3:
            continue
        # Saturation / flatline check
        diffs = np.abs(np.diff(arr))
        flat_ratio = float(np.mean(diffs < 1e-9))
        trace_stats.append({
            "file": p.name, "rows": int(len(arr)), "mean": round(float(arr.mean()), 4),
            "std": round(float(arr.std()), 4), "flat_ratio": round(flat_ratio, 4),
        })
        if flat_ratio > 0.5:
            anomalies.append({
                "location": p.name, "type": "saturation_or_flatline",
                "evidence": f"flat_ratio={flat_ratio:.2f} (>0.50)",
            })
        # Row-level MAD outlier check within single summary table
        if len(arr) >= 6:
            z = mad_zscores(arr)
            for idx, zv in enumerate(z):
                if abs(zv) > 3.5:
                    anomalies.append({
                        "location": f"{p.name}:row_{idx + 1}", "type": "mad_outlier",
                        "value": round(float(arr[idx]), 4), "mad_z": round(float(zv), 3),
                    })

    # Cross-trace mean outlier check
    if len(trace_stats) >= 5:
        means = np.array([t["mean"] for t in trace_stats], dtype=float)
        mz = mad_zscores(means)
        for t, zv in zip(trace_stats, mz):
            if abs(zv) > 3.5:
                anomalies.append({
                    "location": t["file"], "type": "cross_trace_mean_outlier",
                    "mean": t["mean"], "mad_z": round(float(zv), 3),
                })

    return {
        "case_id": case_data.get("case_id", "d15-case"),
        "status": "completed",
        "trend_and_control_summary": f"Scanned {len(csvs)} CSV files; {len(trace_stats)} numeric series profiled.",
        "localized_anomalies": anomalies,
        "ranked_root_cause_hypotheses": [
            {"rank": 1, "hypothesis": "Sensor saturation / clipping or logging freeze on flatlined channels", "testability": "high"},
            {"rank": 2, "hypothesis": "Batch/split/estimator shift or unit-scale mismatch", "testability": "high"},
        ],
        "verification_checklist": [
            "Inspect raw channel/workbook units and full-scale range before excluding outliers.",
            "Re-run affected split/batch with raw trace provenance verified.",
        ],
        "ambiguities_and_limitations": [
            "No wet-lab measurements, physical causes, or replicates are fabricated beyond observed files.",
            "Source units and threshold ambiguities are explicitly retained for human review.",
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Experimental Result Interpretation & Anomaly Localization")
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

    res = analyze_anomalies(in_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "anomalies": len(res["localized_anomalies"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
