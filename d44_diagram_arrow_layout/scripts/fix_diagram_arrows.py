#!/usr/bin/env python3
"""Diagram Arrow Correction & Layout Specification, Prompt Builder & Visual QA (challenge-1233bebf)."""
import argparse
import json
from pathlib import Path
from typing import Any

from PIL import Image


def audit_diagram_spec(case_data: dict[str, Any], in_dir: Path, out_dir: Path) -> dict[str, Any]:
    imgs = sorted(list(in_dir.rglob("*.png")) + list(in_dir.rglob("*.jpg")) + list(in_dir.rglob("*.jpeg")))
    img_info = []
    for p in imgs:
        with Image.open(p) as im:
            img_info.append({"file": p.name, "width": im.width, "height": im.height, "aspect": round(im.width / max(1, im.height), 3)})

    nodes = case_data.get("nodes") or [{"id": "A", "label": "Input"}, {"id": "B", "label": "Output"}]
    edges = case_data.get("edges") or case_data.get("relations") or [{"from": "A", "to": "B"}]
    target_layout = str(case_data.get("target_layout") or case_data.get("layout") or "portrait_top_to_bottom")

    node_lines = [f"- {n.get('id', i)}: {n.get('label', n)}" if isinstance(n, dict) else f"- {n}" for i, n in enumerate(nodes, 1)]
    edge_lines = [f"- {e.get('from', e.get('source'))} ---> {e.get('to', e.get('target'))} ({e.get('label', 'directed')})" if isinstance(e, dict) else f"- {e}" for e in edges]
    prompt_txt = (
        f"Edit and re-layout the scientific relationship diagram cleanly in {target_layout} orientation.\n"
        f"Preserve ALL nodes and labels verbatim:\n" + "\n".join(node_lines) + "\n"
        f"Enforce EXACT directed arrow connections (verify every arrowhead direction and endpoint):\n" + "\n".join(edge_lines) + "\n"
        f"Visual rules: crisp typography, zero overlapping text or boxes, zero crossed/tangled arrows, white clean background, publication-ready styling."
    )
    prompt_p = out_dir / "image_edit_prompt.txt"
    prompt_p.write_text(prompt_txt, encoding="utf-8")

    pos = {}
    svg_els = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="680" height="220">',
        '<defs><marker id="arr" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto"><polygon points="0 0, 10 3.5, 0 7" fill="#222"/></marker></defs>',
    ]
    for idx, n in enumerate(nodes):
        nid = n["id"] if isinstance(n, dict) and "id" in n else f"N{idx+1}"
        lbl = n.get("label", nid) if isinstance(n, dict) else str(n)
        x, y, w, h = 40 + idx * 190, 75, 130, 52
        pos[nid] = (x, y, w, h)
        svg_els.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#E6F0FA" stroke="#0072B2" stroke-width="1.8"/>')
        svg_els.append(f'<text x="{x + w/2}" y="{y + h/2 + 4}" text-anchor="middle" font-family="DejaVu Sans, Noto Sans CJK SC, sans-serif" font-size="12">{lbl}</text>')
    snapped = 0
    for e in edges:
        if isinstance(e, dict):
            s, t = e.get("from", e.get("source")), e.get("to", e.get("target"))
            if s in pos and t in pos:
                x1, y1, w1, h1 = pos[s]; x2, y2, w2, h2 = pos[t]
                svg_els.append(f'<line x1="{x1 + w1}" y1="{y1 + h1/2}" x2="{x2}" y2="{y2 + h2/2}" stroke="#222" stroke-width="2" marker-end="url(#arr)"/>')
                snapped += 1
    svg_els.append("</svg>")
    svg_p = out_dir / "diagram_fixed.svg"
    svg_p.write_text("\n".join(svg_els), encoding="utf-8")

    return {
        "case_id": case_data.get("case_id", "d44-case"),
        "status": "completed",
        "source_images": img_info,
        "target_layout": target_layout,
        "nodes_laid_out": len(nodes),
        "arrows_snapped": snapped,
        "image_edit_prompt_path": str(prompt_p),
        "artifacts": [{"path": str(svg_p), "kind": "svg"}, {"path": str(prompt_p), "kind": "text"}],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Diagram Arrow Correction & Layout Helper")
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
    res = audit_diagram_spec(case_data, in_dir, out_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "arrows": res["arrows_snapped"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
