#!/usr/bin/env python3
"""Research Topic & Novelty Assessment (challenge-041f89c5)."""
import argparse
import json
import re
from pathlib import Path
from typing import Any


def toks(s: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", s.lower()) if len(t) >= 3}


def assess_novelty(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    topic = case_data.get("proposed_topic") or {}
    t_text = f"{topic.get('title', '')} {topic.get('abstract', '')} {' '.join(topic.get('methods', []))}"
    t_set = toks(t_text)
    corpus = case_data.get("prior_works") or []
    if not corpus and (in_dir / "prior_works.json").is_file():
        corpus = json.loads((in_dir / "prior_works.json").read_text(encoding="utf-8"))

    matches = []
    for p in corpus:
        p_text = f"{p.get('title', '')} {p.get('abstract', '')} {' '.join(p.get('methods', []))}"
        p_set = toks(p_text)
        u = len(t_set | p_set)
        sim = round(len(t_set & p_set) / u, 4) if u else 0.0
        matches.append({"id": p.get("id") or p.get("title"), "similarity": sim, "shared_terms": sorted(t_set & p_set)[:12]})
    matches.sort(key=lambda x: -x["similarity"])

    max_sim = matches[0]["similarity"] if matches else 0.0
    tier = "high_local_novelty" if max_sim < 0.25 else ("incremental_overlap" if max_sim < 0.6 else "high_overlap")
    return {
        "case_id": case_data.get("case_id", "d23-case"),
        "status": "completed",
        "novelty_tier": tier,
        "max_similarity": max_sim,
        "closest_prior_works": matches[:5],
        "limitations": ["Novelty assessed strictly against provided finite local corpus; not global novelty."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Research Topic & Novelty Assessment")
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
    res = assess_novelty(case_data, in_dir)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "tier": res["novelty_tier"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
