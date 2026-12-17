#!/usr/bin/env python3
"""Phase 2 Core: LaTeX equation extraction, brace balance, and safe AST arithmetic verification."""
from __future__ import annotations

import argparse
import ast
import json
import operator
import re
from pathlib import Path
from typing import Any

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg}


def safe_eval(expr: str, env: dict[str, float]) -> float:
    node = ast.parse(expr, mode="eval").body
    def _eval(n: ast.AST) -> float:
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return float(n.value)
        if isinstance(n, ast.Name) and n.id in env:
            return float(env[n.id])
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            return OPS[type(n.op)](_eval(n.left), _eval(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS:
            return OPS[type(n.op)](_eval(n.operand))
        raise ValueError(f"Unsupported AST node: {type(n).__name__}")
    return _eval(node)


def braces_balanced(s: str) -> bool:
    bal = 0
    for ch in s:
        if ch == "{":
            bal += 1
        elif ch == "}":
            bal -= 1
            if bal < 0:
                return False
    return bal == 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Parse LaTeX equations and verify arithmetic substitutions safely.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out", default="/app/output/result.json")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8")) if (in_dir / "case.json").is_file() else {}
    text = case_data.get("text", "")
    for p in sorted(in_dir.glob("*.md")) + sorted(in_dir.glob("*.tex")) + sorted(in_dir.glob("*.txt")):
        if p.name != "task.md":
            text += "\n" + p.read_text(encoding="utf-8", errors="replace")

    eqs = re.findall(r"\$\$(.+?)\$\$|\$(.+?)\$", text, flags=re.S)
    parsed_eqs = []
    for idx, (blk, inl) in enumerate(eqs):
        raw = (blk or inl).strip()
        parsed_eqs.append({"id": f"eq-{idx+1}", "latex": raw, "braces_balanced": braces_balanced(raw)})

    subs_results = []
    for s in case_data.get("substitutions", []):
        if not isinstance(s, dict):
            continue
        expr = str(s.get("expr", ""))
        vars_map = {str(k): float(v) for k, v in (s.get("vars") or {}).items()}
        try:
            val = round(safe_eval(expr, vars_map), 6)
            expected = s.get("expected")
            tol = float(s.get("tolerance", 1e-4))
            ok = True if expected is None else abs(val - float(expected)) <= tol
            subs_results.append({"expr": expr, "computed": val, "expected": expected, "within_tolerance": ok})
        except Exception as e:
            subs_results.append({"expr": expr, "error": str(e), "within_tolerance": False})

    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed",
        "equations": parsed_eqs,
        "substitutions": subs_results,
        "uncertainty": ["Only provided text and explicit AST substitutions evaluated."],
    }
    out_p = Path(args.out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "equations": len(parsed_eqs), "substitutions": len(subs_results)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
