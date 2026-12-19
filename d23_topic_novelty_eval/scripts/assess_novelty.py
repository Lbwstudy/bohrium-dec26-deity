#!/usr/bin/env python3
"""Multi-Dimensional Research Topic & Novelty Assessment (challenge-041f89c5)."""
import argparse
import json
import re
from pathlib import Path
from typing import Any


def toks(s: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", s.lower()) if len(t) >= 3}


def jaccard(a: set[str], b: set[str]) -> float:
    u = len(a | b)
    return round(len(a & b) / u, 4) if u else 0.0


def assess_novelty(case_data: dict[str, Any], in_dir: Path) -> dict[str, Any]:
    topic = case_data.get("proposed_topic") or {}
    t_title = toks(str(topic.get("title", "")))
    t_meth = toks(" ".join(topic.get("methods") or []))
    t_all = toks(f"{topic.get('title', '')} {topic.get('abstract', '')} {' '.join(topic.get('methods', []))}")

    corpus = list(case_data.get("prior_works") or [])
    if not corpus and (in_dir / "prior_works.json").is_file():
        corpus = json.loads((in_dir / "prior_works.json").read_text(encoding="utf-8"))

    matches = []
    for p in corpus:
        p_all = toks(f"{p.get('title', '')} {p.get('abstract', '')} {' '.join(p.get('methods', []))}")
        p_meth = toks(" ".join(p.get("methods") or []))
        sim = jaccard(t_all, p_all)
        matches.append({
            "id": p.get("id") or p.get("title"),
            "similarity": sim,
            "method_similarity": jaccard(t_meth, p_meth) if (t_meth and p_meth) else None,
            "shared_terms": sorted(t_all & p_all)[:12],
            "distinct_proposed_terms": sorted(t_all - p_all)[:12],
        })
    matches.sort(key=lambda x: -x["similarity"])

    max_sim = matches[0]["similarity"] if matches else 0.0
    tier = "high_local_novelty" if max_sim < 0.25 else ("incremental_overlap" if max_sim < 0.6 else "high_overlap")
    return {
        "case_id": case_data.get("case_id", "d23-case"),
        "status": "completed",
        "novelty_tier": tier,
        "max_similarity": max_sim,
        "corpus_size": len(corpus),
        "closest_prior_works": matches[:5],
        "limitations": ["Novelty is assessed strictly against the finite local prior-work corpus; global discipline novelty is never claimed."],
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
