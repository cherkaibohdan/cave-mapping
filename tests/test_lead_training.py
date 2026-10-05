import importlib.util
import sys
from pathlib import Path

import pytest

pytest.importorskip("shapely")
pytest.importorskip("sklearn")
from shapely.geometry import Polygon
from shapely.strtree import STRtree

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts" / "lead_training"


def _load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


build = _load("build_va_dataset")
train = _load("train_va_model")


def _cand(lon, lat, half=0.0001):
    ring = [[lon - half, lat - half], [lon + half, lat - half], [lon + half, lat + half], [lon - half, lat + half]]
    return {"lon": lon, "lat": lat, "outline": ring, "width_m": 20.0, "score": 50.0, "score_parts": {},
            "depth_m": 2.0, "mean_depth_m": 1.0, "area_m2": 300.0, "compactness": 0.8, "depth_ratio": 0.1,
            "rim_elev_m": 100.0, "floor_elev_m": 98.0}


def test_label_square_matches_overlap_and_tolerance():
    sq = {"id": "t", "region": "central", "kind": "dense", "cx": -79.44, "cy": 37.78}
    sink = Polygon([(-79.4402, 37.7798), (-79.4398, 37.7798), (-79.4398, 37.7802), (-79.4402, 37.7802)])
    refs = [sink]
    hit = _cand(-79.44, 37.78)
    near = _cand(-79.4397, 37.78, half=0.00003)     # outline ~6 m from the sinkhole: within tolerance
    outside = _cand(-79.4396, 37.78, half=0.00003)  # outline ~15 m away: not a match
    far = _cand(-79.43, 37.785)
    rows = build.label_square(sq, [hit, near, outside, far], refs, STRtree(refs))
    assert [r["label"] for r in rows] == [1, 1, 0, 0]
    assert rows[0]["dips_within_250m"] == 2  # near and outside, not itself or the far one


def test_precision_at_k_is_per_square_mean():
    rows = [{"square": "a", "label": l} for l in (1, 1, 0, 0)] + [{"square": "b", "label": l} for l in (0, 1)]
    scores = [4, 3, 2, 1, 9, 1]
    assert train.precision_at_k(rows, scores, k=2) == pytest.approx((1.0 + 0.5) / 2)


def test_region_split_blocks():
    assert build.region_of(36.9) == "southwest"
    assert build.region_of(37.78) == "central"
    assert build.region_of(38.6) == "north"
