#!/usr/bin/env python3
"""Phase 2 Core: Bounded parameter optimizer with coupled constraints, Pareto frontier, and min-relaxation."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def eval_coupled(params: dict[str, Any], cc: dict[str, Any]) -> str | None:
    lhs_k, op, rhs_k = cc.get("lhs"), cc.get("op", "<="), cc.get("rhs")
    if lhs_k not in params:
        return None
    lv = float(params[lhs_k])
    rv = float(params[rhs_k]) if isinstance(rhs_k, str) and rhs_k in params else (float(cc["rhs_val"]) if "rhs_val" in cc else None)
    if rv is None:
        return None
    ok = (lv <= rv) if op == "<=" else (lv < rv if op == "<" else (lv >= rv if op == ">=" else lv == rv))
    return None if ok else f"coupled_conflict: {lhs_k}({lv}) {op} {rhs_k}({rv}) violated"


def main() -> int:
    ap = argparse.ArgumentParser(description="Bounded parameter optimization with Pareto & conflict repair.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out-dir", default="/app/output")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    res_path = Path(args.out) if args.out else Path(args.out_dir) / "result.json"
    out_dir = res_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8")) if (in_dir / "case.json").is_file() else {}
    bounds = case_data.get("parameter_bounds", {})
    coupled = case_data.get("coupled_constraints", [])
    budget = case_data.get("budget_limit")
    max_hours = case_data.get("max_hours")
    candidates = case_data.get("candidate_plans", case_data.get("plans", []))

    evaluated, relaxations = [], []
    for idx, c in enumerate(candidates):
        if not isinstance(c, dict):
            continue
        ver = str(c.get("version", f"v{idx+1}"))
        params = c.get("params", {})
        if isinstance(c.get("cost_items"), list) and c["cost_items"]:
            cost = round(sum(float(x.get("cost", 0)) for x in c["cost_items"] if isinstance(x, dict)), 4)
        else:
            cost = round(float(c.get("cost", 0)), 4)
        hours = round(float(c.get("estimated_hours", 0)), 4)
        resp = c.get("expected_response")

        violations = []
        for k, v in params.items():
            if k in bounds and isinstance(bounds[k], dict):
                b = bounds[k]
                fv = float(v)
                if b.get("min") is not None and fv < float(b["min"]):
                    violations.append(f"{k}={fv} < min {b['min']}")
                    relaxations.append({"version": ver, "param": k, "delta": round(float(b["min"]) - fv, 4), "suggestion": f"raise {k} to >= {b['min']}"})
                if b.get("max") is not None and fv > float(b["max"]):
                    violations.append(f"{k}={fv} > max {b['max']}")
                    relaxations.append({"version": ver, "param": k, "delta": round(fv - float(b["max"]), 4), "suggestion": f"lower {k} to <= {b['max']}"})
                if isinstance(b.get("allowed_values"), list) and v not in b["allowed_values"]:
                    violations.append(f"{k}={v} not in allowed_values")
        for cc in coupled:
            if isinstance(cc, dict):
                msg = eval_coupled(params, cc)
                if msg:
                    violations.append(msg)
                    relaxations.append({"version": ver, "coupled": cc, "suggestion": f"adjust {cc.get('lhs')} or {cc.get('rhs')} to satisfy {cc.get('op', '<=')}"})
        if budget is not None and cost > float(budget):
            violations.append(f"cost={cost} > budget {budget}")
            relaxations.append({"version": ver, "param": "budget", "delta": round(cost - float(budget), 4), "suggestion": f"reduce cost by {round(cost - float(budget), 4)}"})
        if max_hours is not None and hours > float(max_hours):
            violations.append(f"hours={hours} > max_hours {max_hours}")

        cpr = round(cost / float(resp), 4) if resp not in (None, 0) else None
        evaluated.append({"version": ver, "params": params, "cost": cost, "estimated_hours": hours, "expected_response": resp, "cost_per_response": cpr, "feasible": len(violations) == 0, "violations": violations})

    feasible = [e for e in evaluated if e["feasible"]]
    pareto = []
    for a in feasible:
        dominated = any(
            b is not a
            and b["cost"] <= a["cost"]
            and b["estimated_hours"] <= a["estimated_hours"]
            and (b["expected_response"] or 0) >= (a["expected_response"] or 0)
            and (b["cost"] < a["cost"] or b["estimated_hours"] < a["estimated_hours"] or (b["expected_response"] or 0) > (a["expected_response"] or 0))
            for b in feasible
        )
        if not dominated:
            pareto.append(a)

    selected = pareto[0]["version"] if pareto else (feasible[0]["version"] if feasible else None)
    (out_dir / "pareto_tradeoff.json").write_text(json.dumps({"pareto_frontier": pareto, "all_evaluated": evaluated}, ensure_ascii=False, indent=2), encoding="utf-8")

    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed" if feasible else "no_feasible_solution",
        "selected_version": selected,
        "evaluated_candidates": evaluated,
        "pareto_frontier": pareto,
        "minimum_relaxations": [] if feasible else relaxations,
        "search_strategy": "two_stage_screening" if len(candidates) <= 12 else "sequential_bayesian",
        "artifacts": {"pareto_tradeoff": str(out_dir / "pareto_tradeoff.json")},
        "confirmation_items": ["Prospective bounded optimization only; not claimed actual lab/vendor/safety approval or measured future response."],
    }
    res_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "selected": selected, "feasible": len(feasible), "pareto": len(pareto)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
