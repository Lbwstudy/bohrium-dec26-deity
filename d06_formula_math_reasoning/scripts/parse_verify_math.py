#!/usr/bin/env python3
"""Equation Parsing, Dimensional Audit & Numerical Verification (challenge-7c37626c)."""
import ast
import argparse
import json
import math
import re
from pathlib import Path
from typing import Any

SAFE_FUNCS = {
    "sin": math.sin, "cos": math.cos, "tan": math.tan, "exp": math.exp,
    "log": math.log, "log10": math.log10, "sqrt": math.sqrt, "abs": abs,
    "pi": math.pi, "e": math.e,
}


def safe_eval(expr: str, env: dict[str, float]) -> tuple[float | None, str | None]:
    expr_py = expr.replace("^", "**")
    try:
        node = ast.parse(expr_py, mode="eval")
        for sub in ast.walk(node):
            if isinstance(sub, (ast.Import, ast.ImportFrom, ast.Attribute, ast.Subscript)):
                return None, "disallowed_ast_node"
        code = compile(node, "<expr>", "eval")
        val = eval(code, {"__builtins__": {}}, {**SAFE_FUNCS, **env})
        return float(val), None
    except ZeroDivisionError:
        return None, "division_by_zero"
    except ValueError as exc:
        return None, f"domain_error:{exc}"
    except Exception as exc:
        return None, f"eval_error:{exc}"


def extract_symbols(expr: str) -> list[str]:
    tokens = re.findall(r"\b[A-Za-z_][A-Za-z0-9_]*\b", expr)
    return sorted({t for t in tokens if t not in SAFE_FUNCS})


def audit_equation(eq: dict[str, Any]) -> dict[str, Any]:
    eid = eq.get("id") or "eq"
    lhs = str(eq.get("lhs", "")).strip()
    rhs = str(eq.get("rhs", "")).strip()
    dims = eq.get("dimensions") or {}
    test_vals = eq.get("test_values") or {}

    syms = sorted(set(extract_symbols(lhs) + extract_symbols(rhs)))
    undefined_syms = [s for s in syms if test_vals and s not in test_vals]

    dim_ok = None
    dim_note = "no_dimensions_declared"
    if dims and "lhs" in dims and "rhs" in dims:
        dim_ok = (dims["lhs"] == dims["rhs"])
        dim_note = "homogeneous" if dim_ok else f"mismatch:{dims['lhs']} != {dims['rhs']}"

    num_check: dict[str, Any] = {"evaluated": False}
    if test_vals and lhs and rhs:
        lv, le = safe_eval(lhs, test_vals)
        rv, re_err = safe_eval(rhs, test_vals)
        if le or re_err:
            num_check = {"evaluated": False, "lhs_error": le, "rhs_error": re_err}
        else:
            diff = abs(lv - rv) if (lv is not None and rv is not None) else None
            num_check = {
                "evaluated": True,
                "lhs_val": lv,
                "rhs_val": rv,
                "abs_residual": diff,
                "passed": diff is not None and diff <= float(eq.get("tol", 1e-6)),
            }

    return {
        "id": eid,
        "lhs": lhs,
        "rhs": rhs,
        "symbols": syms,
        "undefined_symbols": undefined_syms,
        "dimensional_audit": {"passed": dim_ok, "note": dim_note},
        "numerical_check": num_check,
    }


def run_math_audit(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    eqs = case_data.get("equations") or []
    if not eqs and (in_dir / "equations.json").is_file():
        eqs = json.loads((in_dir / "equations.json").read_text(encoding="utf-8"))

    audited = [audit_equation(e) for e in eqs]
    all_syms = sorted({s for a in audited for s in a["symbols"]})
    uncertainties = []
    for a in audited:
        if a["undefined_symbols"]:
            uncertainties.append(f"{a['id']}: undefined_symbols={a['undefined_symbols']}")
        if a["dimensional_audit"]["passed"] is False:
            uncertainties.append(f"{a['id']}: {a['dimensional_audit']['note']}")
        nc = a["numerical_check"]
        if nc.get("lhs_error") or nc.get("rhs_error"):
            uncertainties.append(f"{a['id']}: singularity_or_domain_error")

    return {
        "case_id": case_data.get("case_id", "d06-case"),
        "status": "completed",
        "equations": audited,
        "symbol_table": all_syms,
        "uncertainties": uncertainties,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Equation Parsing & Verification")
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

    res = run_math_audit(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "out": str(out_file), "equations": len(res["equations"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
