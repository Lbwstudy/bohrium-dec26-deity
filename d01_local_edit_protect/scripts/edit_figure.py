#!/usr/bin/env python3
"""Phase 2 Local Edit & Version Protection: Patch only target region/text while preserving untouched regions & logging diff."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw

def main() -> int:
    ap = argparse.ArgumentParser(description="Apply localized edit with version protection and diff log.")
    ap.add_argument("--in-image", required=True)
    ap.add_argument("--patch", required=True, help="JSON with bbox=[x1,y1,x2,y2], label, fill")
    ap.add_argument("--out-dir", default="/app/output")
    args = ap.parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    patch = json.loads(Path(args.patch).read_text(encoding="utf-8-sig"))
    with Image.open(args.in_image) as im:
        orig = im.convert("RGB")
    edited = orig.copy()
    draw = ImageDraw.Draw(edited)
    bbox = patch.get("bbox") or [20, 20, 180, 70]
    draw.rectangle(bbox, fill=patch.get("fill", "#FFFFFF"), outline=patch.get("outline", "#1D4ED8"), width=2)
    if patch.get("label"):
        draw.text((bbox[0] + 8, bbox[1] + 8), str(patch["label"]), fill=patch.get("text_color", "#0F172A"))
    out_img = out_dir / "edited_figure.png"
    edited.save(str(out_img))
    diff = ImageChops.difference(orig, edited)
    changed_bbox = diff.getbbox()
    out_log = out_dir / "change_log.md"
    out_log.write_text(f"# Local Edit & Version Protection Log\n- Source SHA256: `{hashlib.sha256(Path(args.in_image).read_bytes()).hexdigest()[:12]}`\n- Target bbox: `{bbox}` | Actual changed bbox: `{changed_bbox}`\n", encoding="utf-8")
    summary = {"status": "completed", "artifacts": {"edited_image": str(out_img), "change_log": str(out_log)}, "metrics": {"changed_bbox": list(changed_bbox) if changed_bbox else None}, "limitations": []}
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, **summary["metrics"]}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
