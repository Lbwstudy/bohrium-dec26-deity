#!/usr/bin/env python3
"""Statistical Analysis & Assumption-Aware Interpretation (challenge-c0e1e220)."""
import argparse
import json
import math
import sqlite3
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats


def load_tabular_sources(in_dir: Path) -> dict[str, pd.DataFrame]:
    dfs: dict[str, pd.DataFrame] = {}
    for p in sorted(in_dir.glob("*.csv")):
        dfs[p.stem] = pd.read_csv(p)
    for p in sorted(in_dir.glob("*.tsv")):
        dfs[p.stem] = pd.read_csv(p, sep="\t")
    for dbp in sorted(list(in_dir.glob("*.db")) + list(in_dir.glob("*.sqlite")) + list(in_dir.glob("*.sqlite3"))):
        conn = sqlite3.connect(str(dbp))
        tables = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
        for t in tables:
            dfs[f"{dbp.stem}.{t}"] = pd.read_sql_query(f'SELECT * FROM "{t}"', conn)
        conn.close()
    return dfs


def bh_fdr(pvals: list[float]) -> list[float]:
    n = len(pvals)
    if n == 0:
        return []
    order = np.argsort(pvals)
    adj = np.empty(n, dtype=float)
    prev = 1.0
    for rank_rev, idx in enumerate(order[::-1]):
        rank = n - rank_rev
        val = min(prev, pvals[idx] * n / rank)
        adj[idx] = val
        prev = val
    return [round(float(x), 6) for x in adj]


def analyze_dataframe(name: str, df: pd.DataFrame) -> dict[str, Any]:
    num_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
    cat_cols = [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c]) and df[c].nunique() <= 10]

    desc = {}
    normality = {}
    for c in num_cols:
        s = df[c].dropna().astype(float)
        if len(s) < 3:
            continue
        desc[c] = {
            "n": int(len(s)), "mean": round(float(s.mean()), 4), "std": round(float(s.std(ddof=1)), 4),
            "median": round(float(s.median()), 4), "iqr": round(float(s.quantile(0.75) - s.quantile(0.25)), 4),
        }
        stat_w, p_w = stats.shapiro(s.iloc[:5000])
        normality[c] = {"test": "shapiro", "p_value": round(float(p_w), 6), "normal_at_0_05": bool(p_w >= 0.05)}

    corr_tests = []
    raw_p = []
    if len(num_cols) >= 2:
        target = num_cols[-1]
        for c in num_cols[:-1]:
            sub = df[[c, target]].dropna()
            if len(sub) < 5:
                continue
            both_norm = normality.get(c, {}).get("normal_at_0_05", False) and normality.get(target, {}).get("normal_at_0_05", False)
            if both_norm:
                r, p = stats.pearsonr(sub[c], sub[target])
                method = "pearson"
            else:
                r, p = stats.spearmanr(sub[c], sub[target])
                method = "spearman"
            corr_tests.append({"x": c, "y": target, "method": method, "r": round(float(r), 4), "p_value": round(float(p), 6), "n": int(len(sub))})
            raw_p.append(float(p))
    if raw_p:
        fdr = bh_fdr(raw_p)
        for t, q in zip(corr_tests, fdr):
            t["fdr_q_value"] = q

    group_tests = []
    if cat_cols and num_cols:
        gcol, ycol = cat_cols[0], num_cols[-1]
        groups = [g[ycol].dropna().astype(float).values for _, g in df.groupby(gcol) if len(g[ycol].dropna()) >= 3]
        if len(groups) == 2:
            _, p_lev = stats.levene(*groups)
            t_s, p_t = stats.ttest_ind(groups[0], groups[1], equal_var=(p_lev >= 0.05))
            u_s, p_u = stats.mannwhitneyu(groups[0], groups[1])
            pooled = math.sqrt(((len(groups[0]) - 1) * np.var(groups[0], ddof=1) + (len(groups[1]) - 1) * np.var(groups[1], ddof=1)) / max(1, len(groups[0]) + len(groups[1]) - 2))
            d = (np.mean(groups[0]) - np.mean(groups[1])) / pooled if pooled > 0 else 0.0
            group_tests.append({"group_col": gcol, "target": ycol, "levene_p": round(float(p_lev), 6), "welch_or_t_p": round(float(p_t), 6), "mann_whitney_p": round(float(p_u), 6), "cohens_d": round(float(d), 4)})
        elif len(groups) >= 3:
            f_s, p_a = stats.f_oneway(*groups)
            h_s, p_k = stats.kruskal(*groups)
            group_tests.append({"group_col": gcol, "target": ycol, "anova_p": round(float(p_a), 6), "kruskal_p": round(float(p_k), 6), "k_groups": len(groups)})

    return {
        "table": name, "rows": int(len(df)), "columns": list(df.columns),
        "descriptives": desc, "normality": normality,
        "correlations": corr_tests, "group_comparisons": group_tests,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Statistical Analysis & Assumption-Aware Interpretation")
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

    dfs = load_tabular_sources(in_dir)
    analyses = [analyze_dataframe(name, df) for name, df in dfs.items()]
    tables_path = out_dir / "stat_tables.json"
    tables_path.write_text(json.dumps(analyses, ensure_ascii=False, indent=2), encoding="utf-8")

    res = {
        "case_id": case_data.get("case_id", "d12-case"),
        "status": "completed",
        "tables_analyzed": [a["table"] for a in analyses],
        "analyses": analyses,
        "artifacts": [{"path": str(tables_path), "kind": "json"}],
    }
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "tables": len(analyses)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
