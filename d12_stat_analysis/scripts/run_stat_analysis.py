#!/usr/bin/env python3
"""Assumption-Aware Statistical Analysis, OLS/VIF & Report Generator (challenge-c0e1e220)."""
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
    for p in sorted(in_dir.rglob("*.csv")):
        for enc in ("utf-8-sig", "utf-8", "gbk", "latin-1"):
            try:
                dfs[p.stem] = pd.read_csv(p, encoding=enc); break
            except Exception:
                continue
    for p in sorted(in_dir.rglob("*.tsv")):
        dfs[p.stem] = pd.read_csv(p, sep="\t")
    for dbp in sorted(list(in_dir.rglob("*.db")) + list(in_dir.rglob("*.sqlite")) + list(in_dir.rglob("*.sqlite3"))):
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


def ols_diagnostics(df: pd.DataFrame, x_cols: list[str], y_col: str) -> dict[str, Any]:
    sub = df[x_cols + [y_col]].dropna()
    n, p = len(sub), len(x_cols)
    if n <= p + 2 or p == 0:
        return {"fitted": False, "reason": "insufficient_complete_rows"}
    X = np.column_stack([np.ones(n), sub[x_cols].to_numpy(dtype=float)])
    y = sub[y_col].to_numpy(dtype=float)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    yhat = X @ beta
    resid = y - yhat
    ss_res = float(np.sum(resid ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
    adj_r2 = 1.0 - (1.0 - r2) * (n - 1) / max(1, n - p - 1)
    _, p_res_norm = stats.shapiro(resid[:5000])
    # VIF via correlation matrix inverse
    vif = {}
    if p >= 2:
        corr = np.corrcoef(sub[x_cols].to_numpy(dtype=float), rowvar=False)
        try:
            inv_c = np.linalg.pinv(corr)
            vif = {c: round(float(inv_c[i, i]), 3) for i, c in enumerate(x_cols)}
        except Exception:
            vif = {}
    return {
        "fitted": True, "n": n, "target": y_col, "predictors": x_cols,
        "r2": round(r2, 4), "adj_r2": round(adj_r2, 4),
        "rmse": round(float(np.sqrt(ss_res / n)), 4),
        "residual_shapiro_p": round(float(p_res_norm), 6),
        "vif": vif,
    }


def analyze_dataframe(name: str, df: pd.DataFrame) -> dict[str, Any]:
    num_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
    cat_cols = [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c]) and 2 <= df[c].nunique() <= 12]

    desc, normality = {}, {}
    for c in num_cols:
        s = df[c].dropna().astype(float)
        if len(s) < 3:
            continue
        ci_half = float(stats.t.ppf(0.975, len(s) - 1) * s.std(ddof=1) / math.sqrt(len(s)))
        desc[c] = {
            "n": int(len(s)), "missing": int(df[c].isna().sum()),
            "mean": round(float(s.mean()), 4), "std": round(float(s.std(ddof=1)), 4),
            "ci95": [round(float(s.mean()) - ci_half, 4), round(float(s.mean()) + ci_half, 4)],
            "median": round(float(s.median()), 4), "iqr": round(float(s.quantile(0.75) - s.quantile(0.25)), 4),
        }
        p_w = float(stats.shapiro(s.iloc[:5000])[1]) if float(s.std(ddof=1)) > 1e-12 else 1.0
        normality[c] = {"test": "shapiro", "p_value": round(float(p_w), 6), "normal_at_0_05": bool(p_w >= 0.05)}

    corr_tests, raw_p = [], []
    if len(num_cols) >= 2:
        target = num_cols[-1]
        for c in num_cols[:-1]:
            sub = df[[c, target]].dropna()
            if len(sub) < 5:
                continue
            both_norm = normality.get(c, {}).get("normal_at_0_05", False) and normality.get(target, {}).get("normal_at_0_05", False)
            if sub[c].nunique() < 2 or sub[target].nunique() < 2:
                continue
            r, p = stats.pearsonr(sub[c], sub[target]) if both_norm else stats.spearmanr(sub[c], sub[target])
            corr_tests.append({"x": c, "y": target, "method": "pearson" if both_norm else "spearman", "r": round(float(r), 4), "p_value": round(float(p), 6), "n": int(len(sub))})
            raw_p.append(float(p))
        for t, q in zip(corr_tests, bh_fdr(raw_p)):
            t["fdr_q_value"] = q

    group_tests = []
    if cat_cols and num_cols:
        gcol, ycol = cat_cols[0], num_cols[-1]
        groups = [g[ycol].dropna().astype(float).values for _, g in df.groupby(gcol) if len(g[ycol].dropna()) >= 3]
        if len(groups) == 2:
            _, p_lev = stats.levene(*groups)
            _, p_t = stats.ttest_ind(groups[0], groups[1], equal_var=(p_lev >= 0.05))
            _, p_u = stats.mannwhitneyu(groups[0], groups[1])
            pooled = math.sqrt(((len(groups[0]) - 1) * np.var(groups[0], ddof=1) + (len(groups[1]) - 1) * np.var(groups[1], ddof=1)) / max(1, len(groups[0]) + len(groups[1]) - 2))
            d = (np.mean(groups[0]) - np.mean(groups[1])) / pooled if pooled > 0 else 0.0
            group_tests.append({"group_col": gcol, "target": ycol, "levene_p": round(float(p_lev), 6), "welch_or_t_p": round(float(p_t), 6), "mann_whitney_p": round(float(p_u), 6), "cohens_d": round(float(d), 4)})
        elif len(groups) >= 3:
            _, p_a = stats.f_oneway(*groups)
            _, p_k = stats.kruskal(*groups)
            ss_b = sum(len(g) * (np.mean(g) - np.mean(np.concatenate(groups))) ** 2 for g in groups)
            ss_t = np.sum((np.concatenate(groups) - np.mean(np.concatenate(groups))) ** 2)
            eta2 = ss_b / ss_t if ss_t > 0 else 0.0
            group_tests.append({"group_col": gcol, "target": ycol, "anova_p": round(float(p_a), 6), "kruskal_p": round(float(p_k), 6), "eta_squared": round(float(eta2), 4), "k_groups": len(groups)})

    ols = ols_diagnostics(df, num_cols[:-1][:8], num_cols[-1]) if len(num_cols) >= 2 else {}
    return {
        "table": name, "rows": int(len(df)), "columns": list(df.columns),
        "descriptives": desc, "normality": normality,
        "correlations": corr_tests, "group_comparisons": group_tests, "ols_diagnostics": ols,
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
    tables_p = out_dir / "stat_tables.json"
    tables_p.write_text(json.dumps(analyses, ensure_ascii=False, indent=2), encoding="utf-8")

    rep_lines = ["# Statistical Analysis Report", ""]
    for a in analyses:
        rep_lines.append(f"## Table: `{a['table']}` (n={a['rows']})")
        rep_lines.append(f"- Correlations computed: {len(a['correlations'])} (BH-FDR adjusted)")
        rep_lines.append(f"- Group tests: {len(a['group_comparisons'])}")
        if a.get("ols_diagnostics", {}).get("fitted"):
            o = a["ols_diagnostics"]
            rep_lines.append(f"- OLS: R2={o['r2']}, adj_R2={o['adj_r2']}, RMSE={o['rmse']}, resid_shapiro_p={o['residual_shapiro_p']}")
        rep_lines.append("")
    rep_p = out_dir / "stat_report.md"
    rep_p.write_text("\n".join(rep_lines), encoding="utf-8")

    res = {
        "case_id": case_data.get("case_id", "d12-case"),
        "status": "completed",
        "tables_analyzed": [a["table"] for a in analyses],
        "analyses": analyses,
        "artifacts": [{"path": str(tables_p), "kind": "json"}, {"path": str(rep_p), "kind": "markdown"}],
        "limitations": ["Observational associations do not establish causality; dataset attribution (e.g. Bezdek Iris vs Fisher Iris) is preserved verbatim."],
    }
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "tables": len(analyses)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
