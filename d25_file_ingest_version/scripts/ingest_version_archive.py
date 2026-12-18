#!/usr/bin/env python3
"""Research File Ingestion, Versioning & Archiving (challenge-2bfd9194)."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any


def stem_family(name: str) -> str:
    s = Path(name).stem.lower()
    s = re.sub(r"[_-]?(v\d+|final|draft|rev\d+|\d{8})$", "", s)
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")


def ingest_archive(in_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    files = sorted([p for p in in_dir.rglob("*") if p.is_file() and p.name != "case.json"])
    manifest = []
    by_hash: dict[str, list[str]] = {}
    families: dict[str, list[str]] = {}
    for f in files:
        sha = hashlib.sha256(f.read_bytes()).hexdigest()[:16]
        rel = str(f.relative_to(in_dir))
        fam = stem_family(f.name)
        manifest.append({"path": rel, "bytes": f.stat().st_size, "sha256": sha, "family": fam})
        by_hash.setdefault(sha, []).append(rel)
        families.setdefault(fam, []).append(rel)

    exact_dups = [paths for paths in by_hash.values() if len(paths) > 1]
    return {
        "case_id": case_data.get("case_id", "d25-case"),
        "status": "completed",
        "files_ingested": len(manifest),
        "manifest": manifest,
        "exact_duplicates": exact_dups,
        "version_families": families,
        "limitations": ["Non-destructive archive manifest; original files are never deleted."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Research File Ingestion & Versioning")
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
    res = ingest_archive(in_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "files": res["files_ingested"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
