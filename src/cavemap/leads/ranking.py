"""Trained sinkhole ranking for detected dips (beta).

A logistic regression fitted on the Virginia pilot (docs/31): dips the app detected in 60 squares,
labelled by whether they match the Virginia Energy sinkhole inventory. The weights live in
``sinkhole_model.json`` next to this file so they can be read, diffed and refitted without code
changes. The output is a 0-100 ranking of "looks like a mapped sinkhole"; it is not a probability
that a cave is there, and it sits beside the transparent algorithm score rather than replacing it.

Only detector pins are ranked; hand-placed and imported points have no measured shape.
"""

from __future__ import annotations

import json
import math
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional, Sequence

MODEL_PATH = Path(__file__).with_name("sinkhole_model.json")
CAP_M = 500.0
NEIGHBOUR_M = 250.0
# Road kinds from cavemap.leads.context.ROAD_LAYERS that are usually built up on embankments.
MAJOR_ROADS = {"highway", "secondary", "ramp", "railroad"}

FEATURES = [
    "depth_m", "mean_depth_m", "log_area", "width_m", "compactness", "depth_ratio",
    "flat_frac", "likely_water", "road_m", "major_road", "water_mapped",
    "nn_dist_m", "dips_within_250m",
]


def neighbour_stats(points: Sequence[Sequence[float]]) -> List[Dict[str, Optional[float]]]:
    """Distance to the nearest other dip and the count within 250 m, for (lon, lat) points."""
    if not points:
        return []
    lat0 = sum(p[1] for p in points) / len(points)
    kx, ky = 111320.0 * math.cos(math.radians(lat0)), 110540.0
    xy = [(p[0] * kx, p[1] * ky) for p in points]
    out = []
    for i, (x, y) in enumerate(xy):
        dists = [math.hypot(x - u, y - v) for j, (u, v) in enumerate(xy) if j != i]
        out.append({"nn_dist_m": min(dists) if dists else None,
                    "dips_within_250m": sum(1 for d in dists if d <= NEIGHBOUR_M)})
    return out


def features(c: Dict) -> List[float]:
    """Feature vector for one dip; ``c`` carries detector, context and neighbour fields."""
    area = max(float(c.get("area_m2") or 0.0), 1.0)
    road = c.get("road_m")
    nn = c.get("nn_dist_m")
    return [
        float(c.get("depth_m") or 0.0), float(c.get("mean_depth_m") or 0.0), math.log10(area),
        float(c.get("width_m") or 0.0), float(c.get("compactness") or 0.0), float(c.get("depth_ratio") or 0.0),
        float(c.get("flat_floor_m2") or 0.0) / area, float(bool(c.get("likely_water"))),
        CAP_M if road is None else min(float(road), CAP_M),
        float(str(c.get("road_kind") or "").lower() in MAJOR_ROADS),
        float(bool(c.get("water_mapped"))),
        CAP_M if nn is None else min(float(nn), CAP_M),
        float(c.get("dips_within_250m") or 0),
    ]


@lru_cache(maxsize=1)
def load_model(path: Path = MODEL_PATH) -> Optional[Dict]:
    if not path.exists():
        return None
    model = json.loads(path.read_text())
    if model.get("features") != FEATURES:
        raise ValueError("sinkhole_model.json was fitted on a different feature list")
    return model


def rank(candidates: Sequence[Dict], model: Optional[Dict] = None) -> Dict[int, float]:
    """0-100 sinkhole ranking for detector pins, keyed by candidate id."""
    model = model or load_model()
    if model is None:
        return {}
    pins = [c for c in candidates if c.get("origin", "detector") == "detector" and c.get("depth_m") is not None]
    stats = neighbour_stats([(c["lon"], c["lat"]) for c in pins])
    out = {}
    for c, s in zip(pins, stats):
        x = features({**c, **s})
        z = model["intercept"] + sum(w * (v - m) / sd for w, v, m, sd in
                                     zip(model["coef"], x, model["mean"], model["scale"]))
        out[int(c["id"])] = round(100.0 / (1.0 + math.exp(-z)), 1)
    return out
