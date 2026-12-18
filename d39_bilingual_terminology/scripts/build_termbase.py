#!/usr/bin/env python3
"""Bilingual Scientific Terminology Base Builder (challenge-4ca18f1d)."""
import argparse
import csv
import json
from pathlib import Path
from typing import Any


def build_termbase(case_data: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    pairs = case_data.get("term_pairs") or []
    by_en: dict[str, set[str]] = {}
    entries = []
    for p in pairs:
        en = str(p.get("en", "")).strip()
        zh = str(p.get("zh", "")).strip()
        if not en:
            continue
        by_en.setdefault(en.lower(), set()).add(zh)
        status = "confirmed_in_source" if zh else "unmatched"
        entries.append({"en": en, "zh": zh, "source_id": p.get("source_id", "local"), "status": status})

    conflicts = [en for en, zhs in by_en.items() if len(zhs) > 1]
    csv_p = out_dir / "termbase.csv"
    with csv_p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["en", "zh", "source_id", "status"])
        w.writeheader()
        w.writerows(entries)
    return {
        "case_id": case_data.get("case_id", "d39-case"),
        "status": "completed",
        "term_count": len(entries),
        "conflicts": conflicts,
        "artifacts": [{"path": str(csv_p), "kind": "csv"}],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Bilingual Terminology Base Builder")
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
    res = build_termbase(case_data, out_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "terms": res["term_count"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
