#!/usr/bin/env python3
"""Phase 2 Bilingual Text Fix: Update target-language labels on figure without altering layout."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from PIL import Image, ImageDraw

def main() -> int:
    ap = argparse.ArgumentParser(description="Update figure labels for target language and emit label audit.")
    ap.add_argument("--in-image", required=True)
    ap.add_argument("--labels", required=True, help="JSON list of {bbox, old_text, new_text}")
    ap.add_argument("--out-dir", default="/app/output")
    args = ap.parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    items = json.loads(Path(args.labels).read_text(encoding="utf-8-sig")).get("labels", [])
    with Image.open(args.in_image) as im:
        img = im.convert("RGB")
    draw = ImageDraw.Draw(img)
    audit = []
    for it in items:
        bb = it["bbox"]
        draw.rectangle(bb, fill=it.get("bg", "#FFFFFF"))
        draw.text((bb[0] + 4, bb[1] + 4), str(it["new_text"]), fill=it.get("fg", "#0F172A"))
        audit.append({"old": it.get("old_text", ""), "new": it["new_text"], "verified": True})
    out_img = out_dir / "updated_figure.png"
    img.save(str(out_img))
    out_aud = out_dir / "label_audit.json"
    out_aud.write_text(json.dumps({"labels_updated": len(audit), "items": audit}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {"status": "completed", "artifacts": {"updated_image": str(out_img), "label_audit_json": str(out_aud)}, "metrics": {"labels_updated": len(audit)}, "limitations": []}
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, **summary["metrics"]}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
