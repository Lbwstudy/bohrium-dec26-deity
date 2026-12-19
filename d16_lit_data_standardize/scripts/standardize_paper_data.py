#!/usr/bin/env python3
"""6-Dimension Literature-Extracted Data Standardization & Cell Provenance Ledger (challenge-f4bca185)."""
import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any

MISSING_TOKENS = {"", "na", "n/a", "nan", "null", "none", "--", "-", "?"}


def load_json_ref(path: Path, default: dict[str, Any]) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def read_csv_multi_enc(path: Path) -> list[dict[str, str]]:
    for enc in ("utf-8-sig", "utf-8", "gb18030", "gbk", "latin-1"):
        try:
            with path.open("r", encoding=enc, newline="") as f:
                return list(csv.DictReader(f))
        except UnicodeDecodeError:
            continue
    return []


def run_standardize(in_dir: Path, out_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    ref_dir = Path(__file__).resolve().parent.parent / "references"
    unit_tbl = load_json_ref(ref_dir / "unit_conversion_table.json", {
        "mg/l": {"factor": 1.0, "target": "mg/L", "rule_id": "U_MGL"},
        "g/l": {"factor": 1000.0, "target": "mg/L", "rule_id": "U_GL"},
        "ug/l": {"factor": 0.001, "target": "mg/L", "rule_id": "U_UGL"},
        "kpa": {"factor": 1.0, "target": "kPa", "rule_id": "U_KPA"},
        "mpa": {"factor": 1000.0, "target": "kPa", "rule_id": "U_MPA"},
        "pa": {"factor": 0.001, "target": "kPa", "rule_id": "U_PA"},
        "s": {"factor": 1.0, "target": "s", "rule_id": "U_S"},
        "min": {"factor": 60.0, "target": "s", "rule_id": "U_MIN"},
        "h": {"factor": 3600.0, "target": "s", "rule_id": "U_H"},
    })
    syn_tbl = load_json_ref(ref_dir / "field_synonym_rules.json", {
        "wt": "wild_type", "wild-type": "wild_type", "ko": "knockout", "ctrl": "control"
    })

    csv_files = sorted(list(in_dir.glob("*.csv")) + list(in_dir.glob("*.tsv")))
    auto_rows, review_rows, ledger = [], [], []
    seen_keys: set[str] = set()

    for cf in csv_files:
        for r_idx, row in enumerate(read_csv_multi_enc(cf), start=1):
            paper_id = (row.get("source_paper_id") or row.get("paper_id") or cf.stem).strip()
            sample_id = (row.get("sample_id") or f"row_{r_idx}").strip()
            comp_key = f"{paper_id}::{sample_id}"
            if comp_key in seen_keys:
                ledger.append({"source_paper_id": paper_id, "input_row_id": r_idx, "rule_id": "R_DEDUP", "action": "dropped_duplicate"})
                continue
            seen_keys.add(comp_key)

            needs_review = False
            out_r: dict[str, Any] = {"source_paper_id": paper_id, "input_row_id": r_idx, "sample_id": sample_id}
            for k, v in row.items():
                if k in ("source_paper_id", "paper_id", "sample_id") or not k:
                    continue
                nk = re.sub(r"\s+", "_", k.strip().lower())
                val = (v or "").strip()
                if val.lower() in MISSING_TOKENS:
                    out_r[nk] = ""
                    ledger.append({"source_paper_id": paper_id, "input_row_id": r_idx, "column": nk, "rule_id": "R_MISSING_KEEP_EMPTY", "action": "preserved_empty"})
                    continue
                low = val.lower()
                if low in syn_tbl:
                    out_r[nk] = syn_tbl[low]
                    ledger.append({"source_paper_id": paper_id, "input_row_id": r_idx, "column": nk, "old": val, "new": out_r[nk], "rule_id": "R_SYNONYM", "action": "canonicalized"})
                    continue
                m = re.match(r"^([-+]?\d+(?:\.\d+)?)\s*([A-Za-z/%_]+)$", val)
                if m:
                    num, u = float(m.group(1)), m.group(2).lower()
                    if u in unit_tbl:
                        spec = unit_tbl[u]
                        out_r[nk] = str(round(num * float(spec["factor"]), 6))
                        ledger.append({"source_paper_id": paper_id, "input_row_id": r_idx, "column": nk, "old": val, "new": out_r[nk], "rule_id": spec["rule_id"], "action": f"converted_to_{spec['target']}"})
                    else:
                        out_r[nk] = val
                        needs_review = True
                        ledger.append({"source_paper_id": paper_id, "input_row_id": r_idx, "column": nk, "old": val, "rule_id": "R_UNKNOWN_UNIT", "action": "routed_to_human_review"})
                else:
                    out_r[nk] = val

            (review_rows if needs_review else auto_rows).append(out_r)

    std_csv, rev_csv, led_json = out_dir / "standardized_table.csv", out_dir / "needs_human_review.csv", out_dir / "change_ledger.json"
    for path, rows in ((std_csv, auto_rows), (rev_csv, review_rows)):
        if rows:
            with path.open("w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
        else:
            path.write_text("", encoding="utf-8")
    led_json.write_text(json.dumps(ledger, ensure_ascii=False, indent=2), encoding="utf-8")

    return {
        "case_id": case_data.get("case_id", "d16-case"),
        "status": "completed",
        "auto_standardized_count": len(auto_rows),
        "needs_human_review_count": len(review_rows),
        "ledger_entries": len(ledger),
        "artifacts": [{"path": str(std_csv), "kind": "csv"}, {"path": str(rev_csv), "kind": "csv"}, {"path": str(led_json), "kind": "json"}],
        "limitations": ["Missing cells are preserved empty without fabrication; unrecognized units route to needs_human_review.csv."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Literature-Extracted Data Standardization")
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
    res = run_standardize(in_dir, out_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "auto": res["auto_standardized_count"], "review": res["needs_human_review_count"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
