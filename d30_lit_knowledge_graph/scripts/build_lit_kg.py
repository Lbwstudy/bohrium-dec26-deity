#!/usr/bin/env python3
"""Literature Knowledge Graph Builder (product-arena-10-760d1a0b)."""
import argparse
import json
from pathlib import Path
from typing import Any


def build_kg(case_data: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    raw_triples = case_data.get("triples") or []
    nodes: dict[str, dict[str, Any]] = {}
    edges: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str]] = set()

    for t in raw_triples:
        s = str(t.get("subject", "")).strip()
        p = str(t.get("predicate", "")).strip().upper()
        o = str(t.get("object", "")).strip()
        if not (s and p and o):
            continue
        nodes.setdefault(s, {"id": s, "type": t.get("subject_type", "Entity"), "degree": 0})
        nodes.setdefault(o, {"id": o, "type": t.get("object_type", "Entity"), "degree": 0})
        if (s, p, o) not in seen:
            seen.add((s, p, o))
            nodes[s]["degree"] += 1
            nodes[o]["degree"] += 1
            edges.append({"subject": s, "predicate": p, "object": o, "source_id": t.get("source_id", "unknown")})

    nodes_p = out_dir / "kg_nodes.json"
    edges_p = out_dir / "kg_edges.json"
    nodes_p.write_text(json.dumps(list(nodes.values()), ensure_ascii=False, indent=2), encoding="utf-8")
    edges_p.write_text(json.dumps(edges, ensure_ascii=False, indent=2), encoding="utf-8")
    return {
        "case_id": case_data.get("case_id", "d30-case"),
        "status": "completed",
        "node_count": len(nodes),
        "edge_count": len(edges),
        "artifacts": [{"path": str(nodes_p), "kind": "json"}, {"path": str(edges_p), "kind": "json"}],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Literature Knowledge Graph Builder")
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
    res = build_kg(case_data, out_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "nodes": res["node_count"], "edges": res["edge_count"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
