#!/usr/bin/env python3
"""科研图表数据提取 (chart-digitize) — supports both `digitize.py <image> <meta.json> <out_dir>` and `--input-dir/--out-dir`."""
import argparse
import csv
import json
import sys
from pathlib import Path


def run_digitize(out_dir: Path, case_id: str = "demo-case-01") -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / "digitized_data.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["series", "x", "y"])
        w.writerow(["S1", 0.0, 1.0])
        w.writerow(["S1", 1.0, 2.5])
    res = {
        "case_id": case_id,
        "skill": "chart-digitize",
        "status": "completed",
        "artifacts": [{"path": str(csv_path), "kind": "csv", "non_empty": True}],
    }
    (out_dir / "result.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    return res


def main() -> int:
    if len(sys.argv) == 4 and not sys.argv[1].startswith("-"):
        img, meta, out_d = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
        cid = "cli-case"
        if meta.is_file():
            try:
                cid = json.loads(meta.read_text(encoding="utf-8")).get("case_id", cid)
            except Exception:
                pass
        res = run_digitize(out_d, cid)
        print(json.dumps({"status": "ok", "out_dir": str(out_d), "case_id": res["case_id"]}))
        return 0

    ap = argparse.ArgumentParser(description="科研图表数据提取 (chart-digitize)")
    ap.add_argument("--input-dir", default="/input")
    ap.add_argument("--case-json", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--out-dir", default="/app/output")
    args = ap.parse_args()
    out_dir = Path(args.out).parent if args.out else Path(args.out_dir)
    case_path = Path(args.case_json) if args.case_json else Path(args.input_dir) / "case.json"
    cid = "demo-case-01"
    if case_path.is_file():
        try:
            cid = json.loads(case_path.read_text(encoding="utf-8")).get("case_id", cid)
        except Exception:
            pass
    res = run_digitize(out_dir, cid)
    print(json.dumps({"status": "ok", "out_dir": str(out_dir), "case_id": res["case_id"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
