"""Train and evaluate the dip ranking model on one or more labelled state datasets.

Every evaluation is held out by geography, so a model cannot score well by memorising neighbouring
squares: leave one region out (train on every other region, both states), and train on one state,
test on the other. The baseline is the app's hand-weighted score. Labels come from state sinkhole
inventories (see build_dataset.py), which are incomplete, so absolute precision is a lower bound.

    python scripts/lead_training/train_model.py --data data/private/training/va-pilot \\
        --data data/private/training/ky-pilot [--export src/cavemap/leads/sinkhole_model.json]

Each dataset directory is read from dips_terrain.jsonl if present (add_terrain.py), else dips.jsonl.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from cavemap.leads import ranking  # noqa: E402

ALL_FEATURES = ranking.FEATURES + ranking.TERRAIN
GEOLOGY = ["carbonate", "carbonate_dist_m"]
N_GEOLOGY = len(GEOLOGY)
GBM = dict(max_iter=250, learning_rate=0.05, max_leaf_nodes=15, min_samples_leaf=30, l2_regularization=1.0,
           random_state=0)


def featurize(r: dict) -> list:
    """The app's base features (cavemap.leads.ranking) plus optional bedrock (Virginia only)."""
    return ranking.features(r) + [np.nan if r.get(k) is None else r[k] for k in GEOLOGY]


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


def load(dirs) -> list:
    rows = []
    for d in dirs:
        path = d / "dips_terrain.jsonl"
        for line in (path if path.exists() else d / "dips.jsonl").open():
            r = json.loads(line)
            r["state"] = d.name.split("-")[0]
            r["group"] = f"{r['state']}:{r['region']}"
            r["square"] = f"{r['state']}:{r['square']}"
            rows.append(r)
    return rows


def matrix(rows, names) -> np.ndarray:
    return np.array([ranking.model_features(r, names) for r in rows], dtype=float)


def fit_logistic(X, y):
    mean = np.nanmean(X, axis=0)
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=3000)).fit(np.where(np.isnan(X), mean, X), y)
    return lambda Z: model.predict_proba(np.where(np.isnan(Z), mean, Z))[:, 1]


def fit_gbm(X, y):
    return HistGradientBoostingClassifier(**GBM).fit(X, y)


def evaluate(rows, y, train_mask, test_mask, X_base, X_all) -> dict:
    te_rows = [r for r, k in zip(rows, test_mask) if k]
    yt, tr = y[test_mask], train_mask
    return {
        "test_dips": int(test_mask.sum()), "test_positive_rate": round(float(yt.mean()), 3),
        "current_score": metrics(te_rows, yt, np.array([r["score"] for r in te_rows])),
        "logistic": metrics(te_rows, yt, fit_logistic(X_base[tr], y[tr])(X_base[test_mask])),
        "boosted_trees": metrics(te_rows, yt, fit_gbm(X_base[tr], y[tr]).predict_proba(X_base[test_mask])[:, 1]),
        "boosted_trees_terrain": metrics(te_rows, yt,
                                         fit_gbm(X_all[tr], y[tr]).predict_proba(X_all[test_mask])[:, 1]),
    }


def export_trees(gbm, names, X, info: dict) -> dict:
    """Serialise a fitted HistGradientBoostingClassifier for cavemap.leads.ranking (pure Python)."""
    trees = []
    for (pred,) in gbm._predictors:
        # Thresholds stay exact: many sit a hair below a rounded data value, and rounding them flips branches.
        trees.append([[int(n["feature_idx"]), float(n["num_threshold"]), int(n["missing_go_to_left"]),
                       int(n["left"]), int(n["right"]), round(float(n["value"]), 6), int(n["is_leaf"])]
                      for n in pred.nodes])
    model = {**info, "kind": "boosted_trees", "features": list(names),
             "baseline": round(float(np.ravel(gbm._baseline_prediction)[0]), 6), "trees": trees}
    # The app must reproduce scikit-learn's scores.
    sk = gbm.predict_proba(X)[:, 1]
    ours = np.array([1.0 / (1.0 + np.exp(-ranking.raw_score(model, list(x)))) for x in X])
    worst = float(np.max(np.abs(sk - ours)))
    if worst > 1e-4:
        raise RuntimeError(f"exported trees disagree with scikit-learn by {worst}")
    return model


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--data", required=True, type=Path, action="append")
    ap.add_argument("--export", type=Path, help="fit boosted trees on all given data and write them as JSON for "
                                                 "cavemap.leads.ranking")
    ap.add_argument("--terrain", action="store_true", help="include terrain features in the exported model")
    ap.add_argument("--report", type=Path, help="where to write the evaluation report (default: first --data)")
    args = ap.parse_args(argv)

    rows = load(args.data)
    y = np.array([r["label"] for r in rows])
    groups = np.array([r["group"] for r in rows])
    states = np.array([r["state"] for r in rows])
    X_base, X_all = matrix(rows, ranking.FEATURES), matrix(rows, ALL_FEATURES)

    report = {"dips": len(rows), "squares": len({r["square"] for r in rows}), "positives": int(y.sum()),
              "features": ALL_FEATURES, "by_group": {}, "leave_region_out": {}, "cross_state": {}}
    for g in sorted(set(groups)):
        m = groups == g
        report["by_group"][g] = {"dips": int(m.sum()), "positives": int(y[m].sum()),
                                 "squares": len({r["square"] for r, k in zip(rows, m) if k})}
    for g in sorted(set(groups)):
        report["leave_region_out"][g] = evaluate(rows, y, groups != g, groups == g, X_base, X_all)
    if len(set(states)) > 1:
        for s in sorted(set(states)):
            report["cross_state"][f"train_other_test_{s}"] = evaluate(rows, y, states != s, states == s, X_base, X_all)
    summary = defaultdict(list)
    for fold in report["leave_region_out"].values():
        for k in ("current_score", "logistic", "boosted_trees", "boosted_trees_terrain"):
            summary[k].append(fold[k])
    report["leave_region_out_mean"] = {k: {m: round(float(np.mean([f[m] for f in v])), 3) for m in v[0]}
                                       for k, v in summary.items()}

    importances = defaultdict(list)
    for g in sorted(set(groups)):
        tr, te = groups != g, groups == g
        pi = permutation_importance(fit_gbm(X_all[tr], y[tr]), X_all[te], y[te], scoring="average_precision",
                                    n_repeats=5, random_state=0)
        for name, v in zip(ALL_FEATURES, pi.importances_mean):
            importances[name].append(v)
    report["feature_importance_avg_precision_drop"] = dict(sorted(
        ((k, round(float(np.mean(v)), 4)) for k, v in importances.items()), key=lambda t: -t[1]))

    if args.export:
        kind = "boosted_trees_terrain" if args.terrain else "boosted_trees"
        names = ALL_FEATURES if args.terrain else ranking.FEATURES
        X = X_all if args.terrain else X_base
        sources = {"va": "Virginia Energy DGMR sinkhole inventory (2023-07)",
                   "ky": "Kentucky Geological Survey LiDAR-derived sinkhole map"}
        present = sorted(set(states))
        info = {
            "name": "Sinkhole ranking v2 (beta): " + " + ".join({"va": "Virginia", "ky": "Kentucky"}[s] for s in present),
            "fitted": date.today().isoformat(),
            "trained_on": f"{len(rows)} app-detected dips in {report['squares']} squares, labelled by the "
                          + " and the ".join(sources[s] for s in present) + "; see docs/31",
            "meaning": "0-100 ranking of 'looks like a mapped sinkhole'. Not a probability of a cave.",
            "held_out": {"leave_region_out_mean": report["leave_region_out_mean"][kind],
                         "current_score_same_test": report["leave_region_out_mean"]["current_score"]},
        }
        model = export_trees(fit_gbm(X, y), names, X, info)
        args.export.write_text(json.dumps(model, separators=(",", ":")) + "\n")
        print(f"model written to {args.export} ({len(model['trees'])} trees)")

    out = args.report or (args.data[0] / "model_report.json")
    out.write_text(json.dumps(report, indent=1))
    print(json.dumps({k: report[k] for k in ("dips", "squares", "positives", "by_group", "leave_region_out_mean",
                                             "cross_state", "feature_importance_avg_precision_drop")}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
