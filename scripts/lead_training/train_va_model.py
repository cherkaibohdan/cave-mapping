"""Train and evaluate a dip ranking model on the Virginia pilot dataset.

Every evaluation is held out by geography: train on two regions, test on the third, so a model
cannot score well by memorising neighbouring squares. The baseline is the app's current
hand-weighted score. Labels come from the Virginia Energy sinkhole inventory (see
build_va_dataset.py), which is incomplete, so absolute precision figures are lower bounds.

    python scripts/lead_training/train_va_model.py --data data/private/training/va-pilot
"""

from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Kinds from cavemap.leads.context.ROAD_LAYERS that are usually built up on embankments.
MAJOR_ROADS = {"highway", "secondary", "ramp", "railroad"}
FEATURES = [
    "depth_m", "mean_depth_m", "log_area", "width_m", "compactness", "depth_ratio",
    "flat_frac", "likely_water", "road_m", "major_road", "water_mapped",
    "nn_dist_m", "dips_within_250m", "carbonate", "carbonate_dist_m",
]
N_GEOLOGY = 2


def featurize(r: dict) -> list:
    road = r.get("road_m")
    return [
        r["depth_m"], r["mean_depth_m"], math.log10(max(r["area_m2"], 1.0)), r["width_m"],
        r["compactness"], r["depth_ratio"],
        (r.get("flat_floor_m2") or 0.0) / max(r["area_m2"], 1.0), r.get("likely_water") or 0,
        500.0 if road is None else min(road, 500.0),
        int(str(r.get("road_kind") or "").lower() in MAJOR_ROADS),
        r.get("water_mapped") or 0,
        500.0 if r.get("nn_dist_m") is None else min(r["nn_dist_m"], 500.0),
        r["dips_within_250m"],
        np.nan if r.get("carbonate") is None else r["carbonate"],
        np.nan if r.get("carbonate_dist_m") is None else r["carbonate_dist_m"],
    ]


def precision_at_k(rows, scores, k=10) -> float:
    """Mean over squares (with >= k dips) of the share of the top k that are mapped sinkholes."""
    by_sq = defaultdict(list)
    for r, s in zip(rows, scores):
        by_sq[r["square"]].append((s, r["label"]))
    vals = [np.mean([l for _, l in sorted(v, key=lambda t: -t[0])[:k]]) for v in by_sq.values() if len(v) >= k]
    return float(np.mean(vals)) if vals else float("nan")


def metrics(rows, y, scores) -> dict:
    return {
        "auc": round(roc_auc_score(y, scores), 3),
        "avg_precision": round(average_precision_score(y, scores), 3),
        "precision_top10": round(precision_at_k(rows, scores, 10), 3),
        "precision_top5": round(precision_at_k(rows, scores, 5), 3),
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--data", required=True, type=Path)
    ap.add_argument("--no-geology", action="store_true", help="drop the bedrock features (ablation)")
    args = ap.parse_args(argv)

    geo = args.data / "dips_geology.jsonl"
    rows = [json.loads(l) for l in (geo if geo.exists() else args.data / "dips.jsonl").open()]
    X = np.array([featurize(r) for r in rows], dtype=float)
    y = np.array([r["label"] for r in rows])
    regions = np.array([r["region"] for r in rows])
    has_carb = not np.isnan(X[:, FEATURES.index("carbonate")]).all()
    feats = FEATURES if has_carb and not args.no_geology else FEATURES[:-N_GEOLOGY]
    X = X[:, : len(feats)]

    report = {"dips": len(rows), "squares": len({r["square"] for r in rows}), "positives": int(y.sum()),
              "features": feats, "by_region": {}, "folds": {}}
    for reg in sorted(set(regions)):
        m = regions == reg
        report["by_region"][reg] = {"dips": int(m.sum()), "positives": int(y[m].sum()),
                                    "squares": len({r["square"] for r, k in zip(rows, m) if k})}

    importances = defaultdict(list)
    for test in sorted(set(regions)):
        tr, te = regions != test, regions == test
        if y[te].sum() == 0 or y[tr].sum() == 0:
            continue
        te_rows = [r for r, k in zip(rows, te) if k]
        gbm = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.05, max_leaf_nodes=15,
                                             min_samples_leaf=30, l2_regularization=1.0, random_state=0)
        gbm.fit(X[tr], y[tr])
        Xl = np.nan_to_num(X, nan=0.5)
        logit = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)).fit(Xl[tr], y[tr])
        fold = {
            "test_dips": int(te.sum()), "test_positive_rate": round(float(y[te].mean()), 3),
            "current_score": metrics(te_rows, y[te], np.array([r["score"] for r in te_rows])),
            "logistic": metrics(te_rows, y[te], logit.predict_proba(Xl[te])[:, 1]),
            "boosted_trees": metrics(te_rows, y[te], gbm.predict_proba(X[te])[:, 1]),
        }
        report["folds"][f"test_on_{test}"] = fold
        pi = permutation_importance(gbm, X[te], y[te], scoring="average_precision", n_repeats=10, random_state=0)
        for name, v in zip(feats, pi.importances_mean):
            importances[name].append(v)
    report["feature_importance_avg_precision_drop"] = dict(sorted(
        ((k, round(float(np.mean(v)), 4)) for k, v in importances.items()), key=lambda t: -t[1]))

    out = args.data / ("model_report_no_geology.json" if args.no_geology else "model_report.json")
    out.write_text(json.dumps(report, indent=1))
    print(json.dumps(report, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
