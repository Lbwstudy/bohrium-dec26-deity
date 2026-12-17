#!/usr/bin/env python3
"""Phase 2 Core: 7-constraint experiment feasibility auditor."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

SEVEN_CONSTRAINTS = [
    "hypotheses_variables",
    "controls",
    "equipment_materials",
    "time_cost_arithmetic",
    "parameter_ranges",
    "risks_exceptions",
    "ethics_safety",
]


def audit_plan(plan: dict[str, Any], budget_limit: float | None) -> dict[str, Any]:
    checks = {}
    for c in SEVEN_CONSTRAINTS:
        if c == "time_cost_arithmetic":
            cost = sum(float(x.get("cost", 0)) for x in plan.get("cost_items", []) if isinstance(x, dict))
            if budget_limit is not None and cost > budget_limit:
                checks[c] = {"verdict": "FAIL", "detail": f"cost {cost} > budget {budget_limit}"}
            elif "cost_items" in plan:
                checks[c] = {"verdict": "PASS", "detail": f"cost {cost}"}
            else:
                checks[c] = {"verdict": "MISSING_INFO", "detail": "cost_items omitted"}
        else:
            val = plan.get(c)
            checks[c] = {"verdict": "PASS" if val else "MISSING_INFO", "detail": "present" if val else "omitted in plan"}
    overall = "FAIL" if any(v["verdict"] == "FAIL" for v in checks.values()) else ("NEEDS_INFO" if any(v["verdict"] == "MISSING_INFO" for v in checks.values()) else "PASS")
    return {"version": plan.get("version", "v1"), "overall": overall, "checks": checks}


def main() -> int:
    ap = argparse.ArgumentParser(description="7-constraint feasibility review.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out", default="/app/output/result.json")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    case_data: dict[str, Any] = {}
    if (in_dir / "case.json").is_file():
        case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8"))

    plans = case_data.get("candidate_plans", [case_data.get("plan", {"version": "v1"})])
    reviews = [audit_plan(p, case_data.get("budget_limit")) for p in plans if isinstance(p, dict)]
    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed",
        "reviews": reviews,
        "confirmation_items": ["Unstated constraints are marked MISSING_INFO, never assumed satisfied."],
    }
    out_p = Path(args.out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "reviewed": len(reviews)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
