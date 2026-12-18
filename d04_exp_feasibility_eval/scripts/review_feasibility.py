#!/usr/bin/env python3
"""Phase 2 Core: 7-constraint feasibility auditor with 4-state resource readiness & ethics routing."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

SEVEN = ["hypotheses_variables", "controls", "equipment_materials", "time_cost_arithmetic", "parameter_ranges", "risks_exceptions", "ethics_safety"]
ETHICS_KEYWORDS = ("human", "animal", "biohazard", "hazardous", "personal_data", "radiation", "人体", "动物", "危化")


def classify_resources(req_list: list[Any], inv: dict[str, str]) -> list[dict[str, str]]:
    out = []
    for r in req_list:
        name = r.get("name", str(r)) if isinstance(r, dict) else str(r)
        state = inv.get(name, r.get("readiness", "needs_procurement") if isinstance(r, dict) else "needs_procurement")
        out.append({"resource": name, "readiness": state})
    return out


def audit_plan(plan: dict[str, Any], budget: float | None, max_hours: float | None, inv: dict[str, str]) -> dict[str, Any]:
    checks: dict[str, Any] = {}
    for c in SEVEN:
        if c == "time_cost_arithmetic":
            items = plan.get("cost_items", [])
            comp_cost = round(sum(float(x.get("cost", float(x.get("unit_price", 0)) * float(x.get("qty", 1)))) for x in items if isinstance(x, dict)), 4)
            claimed_cost = plan.get("claimed_total_cost")
            tb = plan.get("time_breakdown", {})
            comp_hours = round(sum(float(tb.get(k, 0)) for k in ("equipment_hours", "operator_hours", "wait_hours", "turnaround_hours")), 4) if isinstance(tb, dict) and tb else round(float(plan.get("estimated_hours", 0)), 4)

            if claimed_cost is not None and abs(float(claimed_cost) - comp_cost) > 1e-3:
                checks[c] = {"verdict": "CONFLICT", "detail": f"claimed_total_cost={claimed_cost} != computed={comp_cost}"}
            elif budget is not None and comp_cost > float(budget):
                checks[c] = {"verdict": "FAIL", "detail": f"computed_cost={comp_cost} > budget={budget}"}
            elif max_hours is not None and comp_hours > float(max_hours):
                checks[c] = {"verdict": "FAIL", "detail": f"computed_hours={comp_hours} > max_hours={max_hours}"}
            elif items or tb or "estimated_hours" in plan:
                checks[c] = {"verdict": "PASS", "detail": f"cost={comp_cost}, hours={comp_hours}"}
            else:
                checks[c] = {"verdict": "MISSING_INFO", "detail": "cost_items and time_breakdown omitted"}
        elif c == "equipment_materials":
            eq = plan.get("equipment_materials") or plan.get("resources")
            if not eq:
                checks[c] = {"verdict": "MISSING_INFO", "detail": "omitted in plan"}
            else:
                states = classify_resources(eq if isinstance(eq, list) else [eq], inv)
                has_unavail = any(s["readiness"] == "unavailable" for s in states)
                checks[c] = {"verdict": "FAIL" if has_unavail else "PASS", "resources": states}
        elif c == "ethics_safety":
            es = plan.get("ethics_safety")
            txt = json.dumps(plan, ensure_ascii=False).lower()
            triggered = [kw for kw in ETHICS_KEYWORDS if kw in txt]
            if es:
                checks[c] = {"verdict": "PASS", "triggered": triggered, "detail": "explicitly addressed"}
            else:
                checks[c] = {"verdict": "MISSING_INFO", "triggered": triggered, "detail": "ethics/safety approval omitted"}
        else:
            val = plan.get(c)
            checks[c] = {"verdict": "PASS" if val else "MISSING_INFO", "detail": "present" if val else "omitted in plan"}

    verdicts = [v["verdict"] for v in checks.values()]
    overall = "FAIL" if "FAIL" in verdicts else ("CONFLICT" if "CONFLICT" in verdicts else ("NEEDS_INFO" if "MISSING_INFO" in verdicts else "PASS"))
    return {"version": plan.get("version", "v1"), "overall": overall, "checks": checks}


def main() -> int:
    ap = argparse.ArgumentParser(description="7-constraint feasibility auditor.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out-dir", default="/app/output")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    res_path = Path(args.out) if args.out else Path(args.out_dir) / "result.json"
    out_dir = res_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8")) if (in_dir / "case.json").is_file() else {}
    inv = case_data.get("available_resources", {})
    plans = case_data.get("candidate_plans", [case_data.get("plan", {"version": "v1"})])
    reviews = [audit_plan(p, case_data.get("budget_limit"), case_data.get("max_hours"), inv) for p in plans if isinstance(p, dict)]

    (out_dir / "feasibility_matrix.json").write_text(json.dumps(reviews, ensure_ascii=False, indent=2), encoding="utf-8")
    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed",
        "reviews": reviews,
        "artifacts": {"feasibility_matrix": str(out_dir / "feasibility_matrix.json")},
        "confirmation_items": ["Unstated constraints are marked MISSING_INFO, never assumed satisfied."],
    }
    res_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "reviewed": len(reviews)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
