#!/usr/bin/env python3
"""Research Material Classification, Canonical Naming & Exact/Near Deduplication (challenge-666fefb0)."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

EXT_TYPE = {
    ".pdf": "paper", ".md": "note", ".txt": "note", ".docx": "manuscript",
    ".csv": "dataset", ".tsv": "dataset", ".db": "dataset", ".sqlite": "dataset", ".xlsx": "dataset",
    ".py": "code", ".r": "code", ".ipynb": "code", ".m": "code", ".sh": "code",
    ".pptx": "slide", ".svg": "figure", ".png": "figure", ".jpg": "figure",
    ".json": "config_or_data", ".yaml": "config_or_data", ".yml": "config_or_data", ".bib": "bibliography",
}


def norm_stem(name: str) -> str:
    s = Path(name).stem.lower()
    s = re.sub(r"[_-]?(copy|final|v\d+|rev\d+|\d{8}|\(\d+\))$", "", s)
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_") or "item"


def classify_and_dedup(in_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    files = sorted([p for p in in_dir.rglob("*") if p.is_file() and p.name.lower() not in ("case.json", "task.md")])
    seen_sha: dict[str, str] = {}
    seen_stems: dict[str, str] = {}
    proposed_counts: dict[str, int] = {}
    workorder = []
    near_dups = []
    collisions = []

    for f in files:
        rel = str(f.relative_to(in_dir))
        sha = hashlib.sha256(f.read_bytes()).hexdigest()[:16]
        ftype = EXT_TYPE.get(f.suffix.lower(), "other")
        slug = norm_stem(f.name)
        base_prop = f"{ftype}_{slug}{f.suffix.lower()}"
        cnt = proposed_counts.get(base_prop, 0) + 1
        proposed_counts[base_prop] = cnt
        canonical = base_prop if cnt == 1 else f"{ftype}_{slug}_dup{cnt}{f.suffix.lower()}"
        if cnt > 1:
            collisions.append({"original": rel, "base_name": base_prop, "disambiguated": canonical})

        dup_of = seen_sha.get(sha)
        if not dup_of:
            seen_sha[sha] = rel
            if slug in seen_stems:
                near_dups.append({"file": rel, "similar_stem_to": seen_stems[slug], "stem": slug})
            else:
                seen_stems[slug] = rel

        workorder.append({
            "original": rel,
            "category": ftype,
            "proposed_name": canonical,
            "bytes": f.stat().st_size,
            "sha256": sha,
            "duplicate_of": dup_of,
            "action": "quarantine_exact_duplicate" if dup_of else "rename_canonical",
        })

    return {
        "case_id": case_data.get("case_id", "d26-case"),
        "status": "completed",
        "total_files": len(workorder),
        "duplicate_count": sum(1 for w in workorder if w["duplicate_of"]),
        "near_duplicate_candidates": near_dups,
        "naming_collisions_resolved": collisions,
        "workorder": workorder,
        "limitations": ["Generates non-destructive classification/rename/dedup workorder without mutating /input files."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Classifying, Naming & Deduplicating Research Materials")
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
    print(json.dumps({"status": "ok", "files": res["total_files"], "dups": res["duplicate_count"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
