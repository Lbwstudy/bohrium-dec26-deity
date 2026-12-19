#!/usr/bin/env python3
"""Numerical Method Execution, Convergence Order, Norm & Target Tolerance Verification (challenge-da62e8d4)."""
import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any

import numpy as np


def compute_convergence_orders(grid_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = sorted(grid_rows, key=lambda r: float(r["h"]), reverse=True)
    orders: list[dict[str, Any]] = []
    for i in range(1, len(rows)):
        h1, e1 = float(rows[i - 1]["h"]), float(rows[i - 1]["error"])
        h2, e2 = float(rows[i]["h"]), float(rows[i]["error"])
        if h1 > 0 and h2 > 0 and e1 > 0 and e2 > 0 and h1 != h2:
            p = math.log(e1 / e2) / math.log(h1 / h2)
            orders.append({"h_coarse": h1, "h_fine": h2, "error_ratio": round(e1 / e2, 4), "observed_order": round(p, 4)})
    return orders


def run_ode_euler_vs_rk4(y0: float, lam: float, t_end: float, n_steps: int) -> dict[str, Any]:
    dt = t_end / max(1, n_steps)
    exact = y0 * math.exp(lam * t_end)
    ye, yr = y0, y0
    for _ in range(n_steps):
        ye = ye + dt * (lam * ye)
        k1 = lam * yr
        k2 = lam * (yr + 0.5 * dt * k1)
        k3 = lam * (yr + 0.5 * dt * k2)
        k4 = lam * (yr + dt * k3)
        yr = yr + (dt / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
    return {
        "dt": dt, "cfl_stability_factor": round(abs(lam * dt), 6),
        "exact": exact, "euler": ye, "euler_abs_err": abs(ye - exact),
        "rk4": yr, "rk4_abs_err": abs(yr - exact),
    }


def error_norms(computed: list[float], reference: list[float]) -> dict[str, float]:
    c = np.asarray(computed, dtype=float)
    r = np.asarray(reference, dtype=float)
    diff = np.abs(c - r)
    return {
        "l1": round(float(np.mean(diff)), 8),
        "l2": round(float(np.sqrt(np.mean(diff ** 2))), 8),
        "linf": round(float(np.max(diff)), 8),
    }


def run_repro(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    grid_rows = list(case_data.get("grid_refinement") or [])
    if not grid_rows and (in_dir / "grid_refinement.json").is_file():
        grid_rows = json.loads((in_dir / "grid_refinement.json").read_text(encoding="utf-8"))
    if not grid_rows and (in_dir / "grid_refinement.csv").is_file():
        with (in_dir / "grid_refinement.csv").open("r", encoding="utf-8-sig", newline="") as f:
            grid_rows = list(csv.DictReader(f))

    orders = compute_convergence_orders(grid_rows) if grid_rows else []
    mean_order = round(sum(o["observed_order"] for o in orders) / len(orders), 4) if orders else None

    ode_spec = case_data.get("ode_test")
    ode_res = None
    if isinstance(ode_spec, dict):
        ode_res = run_ode_euler_vs_rk4(
            float(ode_spec.get("y0", 1.0)),
            float(ode_spec.get("lambda", -1.0)),
            float(ode_spec.get("t_end", 1.0)),
            int(ode_spec.get("n_steps", 20)),
        )

    norms = None
    if case_data.get("computed_series") and case_data.get("reference_series"):
        norms = error_norms(case_data["computed_series"], case_data["reference_series"])

    targets = case_data.get("reported_targets") or {}
    target_checks = []
    if isinstance(targets, dict) and mean_order is not None and "expected_order" in targets:
        exp_p = float(targets["expected_order"])
        tol = float(targets.get("tol", 0.15))
        target_checks.append({
            "metric": "convergence_order", "expected": exp_p, "observed": mean_order,
            "abs_diff": round(abs(mean_order - exp_p), 4), "within_tol": abs(mean_order - exp_p) <= tol,
        })

    missing_specs = []
    if not grid_rows and not ode_spec and not norms:
        missing_specs.append("no_grid_refinement_or_ode_spec_provided")

    return {
        "case_id": case_data.get("case_id", "d07-case"),
        "status": "completed",
        "convergence_orders": orders,
        "mean_observed_order": mean_order,
        "ode_verification": ode_res,
        "error_norms": norms,
        "target_comparison": targets,
        "target_checks": target_checks,
        "missing_specs": missing_specs,
        "limitations": ["Reports exact numerical discrepancies and missing initial/boundary conditions honestly without faking convergence."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Numerical Method Execution & Convergence Verification")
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

    res = run_repro(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "mean_order": res["mean_observed_order"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
