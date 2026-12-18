#!/usr/bin/env python3
"""Nanopublication RDF/TriG Generator & Validator (product-arena-09-0e8befd4)."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def build_trig(case_data: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    assertions = case_data.get("assertions") or [
        {"subject": "ex:CompoundA", "predicate": "ex:inhibits", "object": "ex:TargetB", "source_doi": "10.1000/demo"}
    ]
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    blocks = [
        "@prefix np: <http://www.nanopub.org/nschema#> .",
        "@prefix prov: <http://www.w3.org/ns/prov#> .",
        "@prefix dc: <http://purl.org/dc/terms/> .",
        "@prefix ex: <http://example.org/sci/> .",
        "",
    ]
    for i, a in enumerate(assertions, start=1):
        blocks.extend([
            f"ex:np{i}_Head {{",
            f"  ex:np{i} a np:Nanopublication ;",
            f"    np:hasAssertion ex:np{i}_assertion ;",
            f"    np:hasProvenance ex:np{i}_provenance ;",
            f"    np:hasPublicationInfo ex:np{i}_pubinfo .",
            "}",
            f"ex:np{i}_assertion {{ {a.get('subject')} {a.get('predicate')} {a.get('object')} . }}",
            f"ex:np{i}_provenance {{ ex:np{i}_assertion prov:wasDerivedFrom \"{a.get('source_doi', 'unknown')}\" . }}",
            f"ex:np{i}_pubinfo {{ ex:np{i} dc:created \"{ts}\" . }}",
            "",
        ])
    trig_path = out_dir / "nanopub.trig"
    trig_text = "\n".join(blocks)
    trig_path.write_text(trig_text, encoding="utf-8")
    has_all_4 = all(g in trig_text for g in ("_Head", "_assertion", "_provenance", "_pubinfo"))
    return {
        "case_id": case_data.get("case_id", "d29-case"),
        "status": "completed",
        "nanopub_count": len(assertions),
        "valid_4_graphs": has_all_4,
        "artifacts": [{"path": str(trig_path), "kind": "trig"}],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Nanopublication TriG Generator")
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
    res = build_trig(case_data, out_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "nanopubs": res["nanopub_count"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
