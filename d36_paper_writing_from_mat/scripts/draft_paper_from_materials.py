#!/usr/bin/env python3
"""Grounded IMRaD Paper Drafting from Research Materials (challenge-308a6fdc)."""
import argparse
import json
from pathlib import Path
from typing import Any


def draft_imrad(case_data: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    mats = case_data.get("materials") or {}
    sections = ["Introduction", "Methods", "Results", "Discussion"]
    draft_lines = ["# Grounded Manuscript Draft", ""]
    evidence_map = []
    missing = []

    for sec in sections:
        key = sec.lower()
        items = mats.get(key) or []
        draft_lines.append(f"## {sec}")
        if not items:
            draft_lines.append(f"[MISSING_MATERIAL: No source material provided for {sec}]")
            missing.append(sec)
        else:
            for it in items:
                mid = it.get("id", "mat")
                txt = it.get("text", "")
                draft_lines.append(f"{txt} [Source: {mid}]")
                evidence_map.append({"section": sec, "material_id": mid})
        draft_lines.append("")

    draft_p = out_dir / "manuscript_draft.md"
    draft_p.write_text("\n".join(draft_lines), encoding="utf-8")
    return {
        "case_id": case_data.get("case_id", "d36-case"),
        "status": "completed",
        "evidence_map": evidence_map,
        "missing_sections": missing,
        "artifacts": [{"path": str(draft_p), "kind": "markdown"}],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Grounded IMRaD Paper Drafting")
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
    res = draft_imrad(case_data, out_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "mapped": len(res["evidence_map"])}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
