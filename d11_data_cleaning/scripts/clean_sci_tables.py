#!/usr/bin/env python3
"""Scientific Table Cleaning & Provenance Audit (challenge-a0e888fa)."""
import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any

MISSING_TOKENS = {"", "na", "n/a", "nan", "null", "none", "--", "-", "?"}
UNIT_FACTORS = {
    "mg/l": (1.0, "mg/L"), "g/l": (1000.0, "mg/L"), "ug/l": (0.001, "mg/L"),
    "kpa": (1.0, "kPa"), "pa": (0.001, "kPa"), "mpa": (1000.0, "kPa"),
    "c": (1.0, "C"), "k": (1.0, "K"),
}


def read_csv_robust(path: Path) -> tuple[list[str], list[dict[str, str]], str]:
    for enc in ("utf-8-sig", "utf-8", "gb18030", "gbk", "latin-1"):
        try:
            text = path.read_text(encoding=enc)
            lines = [ln for ln in text.splitlines() if ln.strip()]
            if not lines:
                return [], [], enc
            delim = "\t" if lines[0].count("\t") > lines[0].count(",") else ","
            reader = csv.DictReader(lines, delimiter=delim)
            headers = [h.strip() for h in (reader.fieldnames or []) if h is not None]
            rows = []
            for r in reader:
                rows.append({(k.strip() if k else ""): (v.strip() if isinstance(v, str) else "") for k, v in r.items()})
            return headers, rows, enc
        except UnicodeDecodeError:
            continue
    raise UnicodeDecodeError("all", b"", 0, 1, f"Cannot decode {path}")


def clean_cell(val: str, col: str, rules: dict[str, Any]) -> tuple[str, str | None, str | None]:
    raw = val.strip()
    if raw.lower() in MISSING_TOKENS:
        return "", "R_MISSING_PRESERVE", "preserved_empty_no_imputation"

    m = re.match(r"^([-+]?\d+(?:\.\d+)?)\s*([A-Za-z/%]+)$", raw)
    if m:
        num_s, unit_s = m.group(1), m.group(2).lower()
        if unit_s in UNIT_FACTORS:
            fac, target_u = UNIT_FACTORS[unit_s]
            conv = round(float(num_s) * fac, 6)
            return str(conv), f"R_UNIT_{unit_s.upper()}", f"converted_to_{target_u}"
        return raw, "R_UNKNOWN_UNIT", "flagged_unknown_unit"

    col_rule = rules.get(col) or {}
    try:
        fval = float(raw)
        lo, hi = col_rule.get("min"), col_rule.get("max")
        if (lo is not None and fval < float(lo)) or (hi is not None and fval > float(hi)):
            return "", "R_OUT_OF_RANGE", f"quarantined_out_of_range({fval})"
        return str(fval), None, None
    except ValueError:
        return raw, None, None


def run_cleaning(case_data: dict[str, Any], in_dir: Path, out_dir: Path) -> dict[str, Any]:
    csv_files = sorted(list(in_dir.glob("*.csv")) + list(in_dir.glob("*.tsv")))
    rules = case_data.get("qc_rules") or {}
    change_log: list[dict[str, Any]] = []
    quarantine_rows: list[dict[str, Any]] = []
    cleaned_rows: list[dict[str, Any]] = []
    encodings_used: dict[str, str] = {}

    for cf in csv_files:
        headers, rows, enc = read_csv_robust(cf)
        encodings_used[cf.name] = enc
        norm_headers = [re.sub(r"\s+", "_", h.lower()) for h in headers]
        hmap = dict(zip(headers, norm_headers))

        for idx, row in enumerate(rows, start=1):
            out_row: dict[str, Any] = {"_source_file": cf.name, "_row_id": idx}
            row_flagged = False
            for h in headers:
                nh = hmap[h]
                old_v = row.get(h, "")
                new_v, rule_id, action = clean_cell(old_v, nh, rules)
                out_row[nh] = new_v
                if rule_id:
                    change_log.append({
                        "file": cf.name, "row_id": idx, "column": nh,
                        "old_value": old_v, "new_value": new_v,
                        "rule_id": rule_id, "action": action,
                    })
                    if rule_id in ("R_OUT_OF_RANGE", "R_UNKNOWN_UNIT"):
                        row_flagged = True
            cleaned_rows.append(out_row)
            if row_flagged:
                quarantine_rows.append(out_row)

    cleaned_csv = out_dir / "cleaned_table.csv"
    if cleaned_rows:
        cols = list(cleaned_rows[0].keys())
        with cleaned_csv.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(cleaned_rows)
    else:
        cleaned_csv.write_text("", encoding="utf-8")

    quar_csv = out_dir / "quarantine_rows.csv"
    if quarantine_rows:
        cols = list(quarantine_rows[0].keys())
        with quar_csv.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(quarantine_rows)
    else:
        quar_csv.write_text("", encoding="utf-8")

    log_json = out_dir / "change_log.json"
    log_json.write_text(json.dumps(change_log, ensure_ascii=False, indent=2), encoding="utf-8")

    return {
        "case_id": case_data.get("case_id", "d11-case"),
        "status": "completed",
        "files_processed": list(encodings_used.keys()),
        "encodings_detected": encodings_used,
        "total_rows": len(cleaned_rows),
        "quarantined_count": len(quarantine_rows),
        "change_count": len(change_log),
        "artifacts": [
            {"path": str(cleaned_csv), "kind": "csv"},
            {"path": str(quar_csv), "kind": "csv"},
            {"path": str(log_json), "kind": "json"},
        ],
        "limitations": [
            "Missing or invalid source values are preserved empty without statistical imputation.",
            "Aggregate table transcription cleaning only; no population-level inference.",
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Scientific Table Cleaning & Provenance Audit")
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

    res = run_cleaning(case_data, in_dir, out_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "rows": res["total_rows"], "changes": res["change_count"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
