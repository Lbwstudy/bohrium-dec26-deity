#!/usr/bin/env python3
"""Phase 2 Core: Bounded experimental parameter optimization & constraint conflict detector."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def main() -> int:
    ap = argparse.ArgumentParser(description="Evaluate bounded experimental parameter candidates.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out", default="/app/output/result.json")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8")) if (in_dir / "case.json").is_file() else {}
    bounds = case_data.get("parameter_bounds", {})
    budget = case_data.get("budget_limit")
    candidates = case_data.get("candidate_plans", [])

    evaluated = []
    for c in candidates:
        if not isinstance(c, dict):
            continue
        params = c.get("params", {})
        cost = float(c.get("cost", 0))
        violations = []
        for k, v in params.items():
            if k in bounds and isinstance(bounds[k], dict):
                lo, hi = bounds[k].get("min"), bounds[k].get("max")
                if lo is not None and float(v) < float(lo):
                    violations.append(f"{k}={v} < min {lo}")
                if hi is not None and float(v) > float(hi):
                    violations.append(f"{k}={v} > max {hi}")
        if budget is not None and cost > float(budget):
            violations.append(f"cost={cost} > budget {budget}")
        evaluated.append({
            "version": c.get("version", "v1"),
            "params": params,
            "cost": cost,
            "expected_response": c.get("expected_response"),
            "feasible": len(violations) == 0,
            "violations": violations,
        })

    feasible = [e for e in evaluated if e["feasible"]]
    selected = feasible[0]["version"] if feasible else None
    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed" if feasible else "no_feasible_solution",
        "selected_version": selected,
        "evaluated_candidates": evaluated,
        "confirmation_items": ["Prospective bounded optimization only; not claimed actual lab/vendor/safety approval."],
    }
    out_p = Path(args.out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "selected": selected, "feasible_count": len(feasible)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
