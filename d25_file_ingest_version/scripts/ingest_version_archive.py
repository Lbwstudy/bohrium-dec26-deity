#!/usr/bin/env python3
"""Research File Ingestion, Version Lineage & Non-Destructive Archiving (challenge-2bfd9194)."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any


def parse_version_info(name: str) -> tuple[str, int]:
    stem = Path(name).stem.lower()
    m = re.search(r"[_-]?v(\d+)$", stem)
    ver = int(m.group(1)) if m else (999 if stem.endswith("final") else 0)
    fam = re.sub(r"[_-]?(v\d+|final|draft|rev\d+|\d{8})$", "", stem)
    fam = re.sub(r"[^a-z0-9]+", "_", fam).strip("_") or "root"
    return fam, ver


def ingest_archive(in_dir: Path, out_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    files = sorted([p for p in in_dir.rglob("*") if p.is_file() and p.name.lower() not in ("case.json", "task.md")])
    manifest, by_hash, families = [], {}, {}
    for f in files:
        sha = hashlib.sha256(f.read_bytes()).hexdigest()[:16]
        rel = str(f.relative_to(in_dir))
        fam, ver = parse_version_info(f.name)
        entry = {"path": rel, "bytes": f.stat().st_size, "sha256": sha, "family": fam, "version_rank": ver}
        manifest.append(entry)
        by_hash.setdefault(sha, []).append(rel)
        families.setdefault(fam, []).append(entry)

    lineage = {}
    for fam, items in families.items():
        ordered = sorted(items, key=lambda x: (x["version_rank"], x["path"]))
        lineage[fam] = [{"path": x["path"], "version_rank": x["version_rank"], "sha256": x["sha256"], "parent": ordered[i - 1]["path"] if i > 0 else None} for i, x in enumerate(ordered)]

    exact_dups = [paths for paths in by_hash.values() if len(paths) > 1]
    led_p = out_dir / "archive_ledger.json"
    led_p.write_text(json.dumps({"manifest": manifest, "lineage": lineage, "exact_duplicates": exact_dups}, ensure_ascii=False, indent=2), encoding="utf-8")

    return {
        "case_id": case_data.get("case_id", "d25-case"),
        "status": "completed",
        "files_ingested": len(manifest),
        "manifest": manifest,
        "exact_duplicates": exact_dups,
        "version_families": {k: [x["path"] for x in v] for k, v in families.items()},
        "version_lineage": lineage,
        "artifacts": [{"path": str(led_p), "kind": "json"}],
        "limitations": ["Non-destructive archive ledger; original input files remain untouched."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Research File Ingestion, Versioning & Archiving")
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
    res = ingest_archive(in_dir, out_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "files": res["files_ingested"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
