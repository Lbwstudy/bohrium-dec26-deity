#!/usr/bin/env python3
"""Classifying, Naming & Deduplicating Research Materials (challenge-666fefb0)."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

EXT_TYPE = {
    ".pdf": "paper", ".md": "note", ".txt": "note",
    ".csv": "dataset", ".tsv": "dataset", ".db": "dataset", ".xlsx": "dataset",
    ".py": "code", ".r": "code", ".ipynb": "code",
    ".pptx": "slide", ".svg": "figure", ".png": "figure",
}


def classify_and_dedup(in_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    files = sorted([p for p in in_dir.rglob("*") if p.is_file() and p.name != "case.json"])
    seen_sha: dict[str, str] = {}
    workorder = []
    for f in files:
        sha = hashlib.sha256(f.read_bytes()).hexdigest()[:16]
        ftype = EXT_TYPE.get(f.suffix.lower(), "other")
        slug = re.sub(r"[^a-z0-9]+", "_", f.stem.lower()).strip("_") or "item"
        canonical = f"{ftype}_{slug}{f.suffix.lower()}"
        dup_of = seen_sha.get(sha)
        if not dup_of:
            seen_sha[sha] = f.name
        workorder.append({
            "original": str(f.relative_to(in_dir)),
            "category": ftype,
            "proposed_name": canonical,
            "sha256": sha,
            "duplicate_of": dup_of,
        })
    return {
        "case_id": case_data.get("case_id", "d26-case"),
        "status": "completed",
        "total_files": len(workorder),
        "duplicate_count": sum(1 for w in workorder if w["duplicate_of"]),
        "workorder": workorder,
        "limitations": ["Produces non-destructive rename/dedup workorder without modifying /input."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Classifying, Naming & Deduplicating")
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
    res = classify_and_dedup(in_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "files": res["total_files"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
