#!/usr/bin/env python3
"""Phase 2 Core: Execute candidate numerical methods and compare metrics against pre-specified tolerance."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


def main() -> int:
    ap = argparse.ArgumentParser(description="Run candidate numerical scripts and verify metrics within tolerance.")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--out", default="/app/output/result.json")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    case_data = json.loads((in_dir / "case.json").read_text(encoding="utf-8")) if (in_dir / "case.json").is_file() else {}
    methods = case_data.get("candidate_methods", [])
    if not methods:
        methods = [{"name": p.name, "script": p.name} for p in sorted(in_dir.glob("*.py"))]

    runs = []
    for m in methods:
        if not isinstance(m, dict):
            continue
        sp = in_dir / str(m.get("script", ""))
        if not sp.is_file():
            runs.append({"name": m.get("name"), "status": "missing_script", "within_tolerance": False})
            continue
        r = subprocess.run([sys.executable, "-B", str(sp)], capture_output=True, text=True, timeout=20)
        obs = None
        try:
            obs = json.loads(r.stdout.strip().splitlines()[-1]) if r.stdout.strip() else None
        except Exception:
            obs = r.stdout.strip()
        target = m.get("target")
        tol = float(m.get("tolerance", 1e-3))
        within = False
        if isinstance(obs, dict) and "value" in obs and target is not None:
            within = abs(float(obs["value"]) - float(target)) <= tol
        runs.append({"name": m.get("name", sp.name), "returncode": r.returncode, "observed": obs, "target": target, "tolerance": tol, "within_tolerance": within})

    result = {
        "case_id": case_data.get("case_id", "unknown"),
        "status": "completed",
        "python_version": sys.version.split()[0],
        "method_runs": runs,
        "uncertainty": ["Synthetic candidate numerical methods only; missing original author repos noted."],
    }
    out_p = Path(args.out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "runs": len(runs)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
