#!/usr/bin/env python3
"""Experimental Plan Generation & Constraint Validation (challenge-cf1995b5)."""
import argparse
import json
from pathlib import Path
from typing import Any


def validate_plan(plan: dict[str, Any], constraints: dict[str, Any]) -> dict[str, Any]:
    pid = plan.get("version") or plan.get("plan_id") or "unnamed"
    violations: list[str] = []

    # 1. Finite parameter domain checks
    domains = constraints.get("parameter_domains") or {}
    params = plan.get("parameters") or {}
    for k, dom in domains.items():
        if k not in params:
            violations.append(f"missing_param:{k}")
            continue
        val = params[k]
        if isinstance(dom, list) and val not in dom:
            violations.append(f"param_out_of_domain:{k}={val} not in {dom}")
        elif isinstance(dom, dict):
            lo, hi = dom.get("min"), dom.get("max")
            if lo is not None and float(val) < float(lo):
                violations.append(f"param_below_min:{k}={val}<{lo}")
            if hi is not None and float(val) > float(hi):
                violations.append(f"param_above_max:{k}={val}>{hi}")

    # 2. Real arithmetic budget & booking hours
    unit_prices = constraints.get("unit_prices") or {}
    items = plan.get("resources") or {}
    total_cost = 0.0
    cost_breakdown: dict[str, float] = {}
    for item_name, qty in items.items():
        price = float(unit_prices.get(item_name, 0.0))
        sub = round(float(qty) * price, 4)
        cost_breakdown[item_name] = sub
        total_cost += sub
    total_cost = round(total_cost, 4)

    max_budget = constraints.get("max_budget")
    if max_budget is not None and total_cost > float(max_budget):
        violations.append(f"budget_exceeded:{total_cost}>{max_budget}")

    booking_hours = float(plan.get("booking_hours", 0.0))
    max_hours = constraints.get("max_booking_hours")
    if max_hours is not None and booking_hours > float(max_hours):
        violations.append(f"booking_hours_exceeded:{booking_hours}>{max_hours}")

    # 3. Control-group & risk mitigation checks
    req_controls = set(constraints.get("required_controls") or ["positive", "negative"])
    present_controls = set(str(c).lower() for c in (plan.get("controls") or []))
    missing_ctrl = sorted(req_controls - present_controls)
    if missing_ctrl:
        violations.append(f"missing_controls:{missing_ctrl}")

    risks = plan.get("risk_mitigations") or []
    if not risks:
        violations.append("missing_risk_mitigations")

    return {
        "plan_id": pid,
        "feasible": len(violations) == 0,
        "violations": violations,
        "total_cost": total_cost,
        "cost_breakdown": cost_breakdown,
        "booking_hours": booking_hours,
        "controls_present": sorted(present_controls),
        "risk_count": len(risks),
    }


def run_protocol_design(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    constraints = case_data.get("constraints") or {}
    if not constraints and (in_dir / "constraints.json").is_file():
        constraints = json.loads((in_dir / "constraints.json").read_text(encoding="utf-8"))

    candidates = case_data.get("candidate_plans") or case_data.get("plans") or []
    if not candidates and (in_dir / "candidate_plans.json").is_file():
        candidates = json.loads((in_dir / "candidate_plans.json").read_text(encoding="utf-8"))

    evaluated = [validate_plan(p, constraints) for p in candidates]
    feasible_list = [e for e in evaluated if e["feasible"]]
    selected = min(feasible_list, key=lambda x: (x["total_cost"], x["booking_hours"])) if feasible_list else None

    diffs: list[dict[str, Any]] = []
    for i in range(1, len(evaluated)):
        prev, curr = evaluated[i - 1], evaluated[i]
        diffs.append({
            "from": prev["plan_id"],
            "to": curr["plan_id"],
            "cost_delta": round(curr["total_cost"] - prev["total_cost"], 4),
            "resolved_violations": sorted(set(prev["violations"]) - set(curr["violations"])),
        })

    return {
        "case_id": case_data.get("case_id", "d03-case"),
        "status": "completed" if selected else "no_feasible_plan",
        "evaluated_plans": evaluated,
        "selected_plan": selected,
        "revision_diffs": diffs,
        "limitations": [
            "Planning scenario validated against prospective resource/price/booking contracts only.",
            "Not claimed as actual laboratory execution, vendor quote, safety approval, or measured future response.",
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Experimental Plan Generation & Constraint Validation")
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

    res = run_protocol_design(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": res["status"], "out": str(out_file)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
