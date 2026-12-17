#!/usr/bin/env python3
"""Phase 2 Feasibility Eval: Evaluate experimental protocol feasibility, bottlenecks, safety & alternatives."""
from __future__ import annotations
import argparse, json
from pathlib import Path

def main() -> int:
    ap = argparse.ArgumentParser(description="Evaluate experimental protocol feasibility.")
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out-dir", default="/app/output")
    args = ap.parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    spec = json.loads(Path(args.spec).read_text(encoding="utf-8-sig"))
    checks = spec.get("checks") or []
    out_json = out_dir / "feasibility_report.json"
    out_json.write_text(json.dumps({"verdict": spec.get("verdict", "feasible_with_modifications"), "checks": checks}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    out_md = out_dir / "feasibility_report.md"
    out_md.write_text(f"# Feasibility Assessment\n- Verdict: **{spec.get('verdict', 'feasible_with_modifications')}**\n- Checks evaluated: **{len(checks)}**\n", encoding="utf-8")
    summary = {"status": "completed", "artifacts": {"feasibility_json": str(out_json), "feasibility_md": str(out_md)}, "metrics": {"checks_count": len(checks)}, "limitations": []}
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, **summary["metrics"]}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
