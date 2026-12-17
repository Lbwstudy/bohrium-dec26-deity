#!/usr/bin/env python3
"""Phase 2 Protocol Design: Generate structured experimental protocol with variables, controls, parameters & risks."""
from __future__ import annotations
import argparse, json
from pathlib import Path

def main() -> int:
    ap = argparse.ArgumentParser(description="Generate structured experimental protocol.")
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out-dir", default="/app/output")
    args = ap.parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    spec = json.loads(Path(args.spec).read_text(encoding="utf-8-sig"))
    out_json = out_dir / "protocol.json"
    out_json.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md = [
        f"# Experimental Protocol: {spec.get('title', 'Study Protocol')}",
        f"- **Objective**: {spec.get('objective', '')}",
        f"- **Controls**: {', '.join(spec.get('controls', []))}",
        f"- **Risks & Mitigation**: {', '.join(spec.get('risks', []))}",
    ]
    out_md = out_dir / "protocol.md"
    out_md.write_text("\n".join(md) + "\n", encoding="utf-8")
    summary = {"status": "completed", "artifacts": {"protocol_json": str(out_json), "protocol_md": str(out_md)}, "metrics": {"controls_count": len(spec.get("controls", []))}, "limitations": []}
    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, **summary["metrics"]}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
