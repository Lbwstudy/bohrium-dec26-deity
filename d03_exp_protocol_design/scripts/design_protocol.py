#!/usr/bin/env python3
"""Phase 2 Core: Versioned experiment protocol builder & arithmetic verifier."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def evaluate_plan(plan: dict[str, Any], budget_limit: float | None, max_hours: float | None) -> dict[str, Any]:
    items = plan.get("cost_items", [])
    total_cost = round(sum(float(x.get("cost", 0)) for x in items if isinstance(x, dict)), 4)
    total_hours = round(float(plan.get("estimated_hours", 0)), 4)
    budget_ok = True if budget_limit is None else (total_cost <= budget_limit)
    time_ok = True if max_hours is None else (total_hours <= max_hours)
    return {
        "version": plan.get("version", "v1"),
        "total_cost": total_cost,
        "budget_ok": budget_ok,
        "total_hours": total_hours,
        "time_ok": time_ok,
        "feasible": budget_ok and time_ok,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate and verify versioned experiment protocols.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out", default="/app/output/result.json")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    case_data: dict[str, Any] = {}
    if (in_dir / "case.json").is_file():
        case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8"))

    budget = case_data.get("budget_limit")
    max_h = case_data.get("max_hours")
    plans = case_data.get("candidate_plans", [{"version": "v1", "cost_items": [], "estimated_hours": 0}])
    evals = [evaluate_plan(p, budget, max_h) for p in plans if isinstance(p, dict)]
    selected = next((e["version"] for e in evals if e["feasible"]), evals[0]["version"] if evals else "v1")

    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed",
        "selected_plan_version": selected,
        "versioned_evaluations": evals,
        "six_elements": {
            "hypotheses_variables": case_data.get("hypotheses", []),
            "controls": case_data.get("controls", []),
            "equipment_reagents": case_data.get("resources", []),
            "time_cost": evals,
            "parameter_bounds": case_data.get("parameter_bounds", {}),
            "risks_contingencies": case_data.get("risks", []),
        },
        "confirmation_items": ["Prospective planning scenario only; lab booking, vendor quotes, and safety approvals require human confirmation."],
    }
    out_p = Path(args.out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "selected": selected, "plans": len(evals)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
