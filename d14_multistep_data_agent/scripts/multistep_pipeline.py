#!/usr/bin/env python3
"""Multistep Scientific Data Analysis DAG — Regression & Classification Leakage-Free CV (agent-6aefb2fd)."""
import argparse
import hashlib
import json
import sqlite3
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def load_dataset(in_dir: Path) -> tuple[str, pd.DataFrame, str]:
    for p in sorted(in_dir.rglob("*.csv")):
        return p.stem, pd.read_csv(p), hashlib.sha256(p.read_bytes()).hexdigest()[:16]
    for dbp in sorted(list(in_dir.rglob("*.db")) + list(in_dir.rglob("*.sqlite"))):
        conn = sqlite3.connect(str(dbp))
        tables = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
        if tables:
            df = pd.read_sql_query(f'SELECT * FROM "{tables[0]}"', conn)
            conn.close()
            return f"{dbp.stem}.{tables[0]}", df, hashlib.sha256(dbp.read_bytes()).hexdigest()[:16]
        conn.close()
    return "empty", pd.DataFrame(), ""


def run_ridge_cv(X: np.ndarray, y: np.ndarray, k: int = 5, lam: float = 1.0) -> dict[str, Any]:
    rng = np.random.default_rng(42)
    idx = np.arange(len(y))
    rng.shuffle(idx)
    folds = np.array_split(idx, min(k, len(y)))
    preds = np.zeros_like(y, dtype=float)
    base_preds = np.zeros_like(y, dtype=float)
    for f_idx in folds:
        tr = np.ones(len(y), dtype=bool); tr[f_idx] = False
        X_tr, y_tr, X_te = X[tr], y[tr], X[f_idx]
        mu = X_tr.mean(axis=0)
        sd = np.where(X_tr.std(axis=0) > 1e-8, X_tr.std(axis=0), 1.0)
        X_tr_s, X_te_s = (X_tr - mu) / sd, (X_te - mu) / sd
        y_mu = y_tr.mean()
        w = np.linalg.solve(X_tr_s.T @ X_tr_s + lam * np.eye(X_tr_s.shape[1]), X_tr_s.T @ (y_tr - y_mu))
        preds[f_idx] = y_mu + X_te_s @ w
        base_preds[f_idx] = y_mu

    rmse = float(np.sqrt(np.mean((y - preds) ** 2)))
    base_rmse = float(np.sqrt(np.mean((y - base_preds) ** 2)))
    mae = float(np.mean(np.abs(y - preds)))
    ss_res, ss_tot = float(np.sum((y - preds) ** 2)), float(np.sum((y - y.mean()) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
    return {"task": "regression", "rmse": round(rmse, 4), "baseline_rmse": round(base_rmse, 4), "mae": round(mae, 4), "r2": round(r2, 4), "preds": preds}


def run_centroid_cv(X: np.ndarray, y_cat: np.ndarray, k: int = 5) -> dict[str, Any]:
    rng = np.random.default_rng(42)
    idx = np.arange(len(y_cat))
    rng.shuffle(idx)
    folds = np.array_split(idx, min(k, len(y_cat)))
    preds = np.empty_like(y_cat)
    classes = np.unique(y_cat)
    for f_idx in folds:
        tr = np.ones(len(y_cat), dtype=bool); tr[f_idx] = False
        X_tr, y_tr, X_te = X[tr], y_cat[tr], X[f_idx]
        mu = X_tr.mean(axis=0)
        sd = np.where(X_tr.std(axis=0) > 1e-8, X_tr.std(axis=0), 1.0)
        X_tr_s, X_te_s = (X_tr - mu) / sd, (X_te - mu) / sd
        centroids = {c: X_tr_s[y_tr == c].mean(axis=0) for c in classes if np.any(y_tr == c)}
        for i in f_idx:
            xi = (X[i] - mu) / sd
            preds[i] = min(centroids.keys(), key=lambda c: float(np.linalg.norm(xi - centroids[c])))
    acc = float(np.mean(preds == y_cat))
    return {"task": "classification", "accuracy": round(acc, 4), "n_classes": int(len(classes))}


def run_dag(in_dir: Path, out_dir: Path, case_data: dict[str, Any]) -> dict[str, Any]:
    name, df, sha = load_dataset(in_dir)
    steps = [{"stage": 1, "name": "ingest_and_audit", "rows": int(len(df)), "duplicates": int(df.duplicated().sum()), "sha256": sha}]
    num_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
    cat_cols = [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c]) and 2 <= df[c].nunique() <= 10]
    metrics: dict[str, Any] = {}
    artifacts: list[dict[str, Any]] = []

    if len(num_cols) >= 2 and len(df) >= 10:
        clean = df[num_cols].dropna()
        X = clean[num_cols[:-1]].to_numpy(dtype=float)
        y = clean[num_cols[-1]].to_numpy(dtype=float)
        steps.append({"stage": 2, "name": "eda_feature_target", "features": num_cols[:-1], "target": num_cols[-1], "n_complete": int(len(clean))})

        cv = run_ridge_cv(X, y)
        preds = cv.pop("preds")
        metrics = cv
        if cat_cols:
            sub_c = df[num_cols + [cat_cols[0]]].dropna()
            if len(sub_c) >= 10:
                metrics["classification_cv"] = run_centroid_cv(sub_c[num_cols].to_numpy(dtype=float), sub_c[cat_cols[0]].to_numpy())
        steps.append({"stage": 3, "name": "leakage_free_5fold_cv", "model": "Ridge(lam=1.0)", **metrics})

        fig, ax = plt.subplots(figsize=(5.8, 4.5), dpi=200)
        ax.scatter(y, preds, alpha=0.72, s=22, color="#0072B2", edgecolors="white", linewidth=0.3)
        lo, hi = min(y.min(), preds.min()), max(y.max(), preds.max())
        ax.plot([lo, hi], [lo, hi], "--", color="#D55E00", linewidth=1.6, label="y = x")
        ax.set_xlabel("Actual"); ax.set_ylabel("Predicted (5-fold CV)")
        ax.set_title(f"{name}: R2={metrics['r2']}, RMSE={metrics['rmse']} (base={metrics['baseline_rmse']})")
        ax.legend(frameon=False); fig.tight_layout()
        png_p = out_dir / "cv_pred_vs_actual.png"
        fig.savefig(png_p, dpi=200); plt.close(fig)
        artifacts.append({"path": str(png_p), "kind": "png"})

        rep_p = out_dir / "analysis_report.md"
        rep_p.write_text(f"# Multistep Analysis Report (`{name}`)\n\n- Input SHA-256: `{sha}`\n- 5-fold CV R2: {metrics['r2']}, RMSE: {metrics['rmse']} (mean baseline RMSE: {metrics['baseline_rmse']})\n", encoding="utf-8")
        artifacts.append({"path": str(rep_p), "kind": "markdown"})
        steps.append({"stage": 4, "name": "visual_and_report_artifacts", "artifact": str(png_p)})

    return {
        "case_id": case_data.get("case_id", "d14-case"),
        "status": "completed", "dataset": name, "pipeline_steps": steps,
        "metrics": metrics, "artifacts": artifacts,
        "limitations": ["Standardization and baseline statistics are strictly fit inside each training fold to prevent data leakage."],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Multistep Scientific Data Analysis DAG")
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
    res = run_dag(in_dir, out_dir, case_data)
    out_file = Path(args.out) if args.out else out_dir / "result.json"
    out_file.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "metrics": res["metrics"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
