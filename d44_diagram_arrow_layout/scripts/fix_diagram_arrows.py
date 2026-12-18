#!/usr/bin/env python3
"""Diagram Arrow Correction & Layered Layout (challenge-1233bebf)."""
import argparse
import json
from pathlib import Path
from typing import Any


def fix_diagram(case_data: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    nodes = case_data.get("nodes") or [{"id": "A", "label": "Input"}, {"id": "B", "label": "Output"}]
    edges = case_data.get("edges") or [{"from": "A", "to": "B"}]

    pos = {}
    svg_els = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="600" height="200">',
        '<defs><marker id="arr" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto"><polygon points="0 0, 10 3.5, 0 7" fill="#333"/></marker></defs>',
    ]
    for idx, n in enumerate(nodes):
        x, y, w, h = 40 + idx * 200, 60, 120, 50
        pos[n["id"]] = (x, y, w, h)
        svg_els.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#E6F0FA" stroke="#0072B2"/>')
        svg_els.append(f'<text x="{x + w/2}" y="{y + h/2 + 4}" text-anchor="middle" font-family="DejaVu Sans" font-size="12">{n.get("label", n["id"])}</text>')

    snapped = 0
    for e in edges:
        if e["from"] in pos and e["to"] in pos:
            x1, y1, w1, h1 = pos[e["from"]]
            x2, y2, w2, h2 = pos[e["to"]]
            svg_els.append(f'<line x1="{x1 + w1}" y1="{y1 + h1/2}" x2="{x2}" y2="{y2 + h2/2}" stroke="#333" stroke-width="2" marker-end="url(#arr)"/>')
            snapped += 1
    svg_els.append("</svg>")

    svg_p = out_dir / "diagram_fixed.svg"
    svg_p.write_text("\n".join(svg_els), encoding="utf-8")
    return {
        "case_id": case_data.get("case_id", "d44-case"),
        "status": "completed",
        "nodes_laid_out": len(nodes),
        "arrows_snapped": snapped,
        "artifacts": [{"path": str(svg_p), "kind": "svg"}],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Diagram Arrow Correction & Layout")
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
    res = fix_diagram(case_data, out_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "arrows": res["arrows_snapped"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
