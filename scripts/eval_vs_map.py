"""Score automatic plan drafts against hand-drawn cave maps.

usage: .venv/bin/python scripts/eval_vs_map.py [--config data/private/maps/maps.json]
                                                [--scans data/private/ian/scans] [--out data/processed/map_eval]

For each map in the (private) config:
  1. Map passage mask: crop the plan view, blank excluded boxes, threshold ink, close small gaps, fill enclosed
     areas, open to drop leader lines and text, keep the large components.
  2. Draft mask: run plan_outlines on each scan (Y-up GLB rotated to Z-up) and rasterise the walls (and the
     dashed max extent) at the map's own scale-bar resolution.
  3. Fit: scale fixed to the scale bar. Search rotation (2 deg, refined to 0.5 deg) and mirror; translation by FFT
     cross-correlation, maximising overlap. A second, free-scale search reports the scale ratio that would fit
     best (1.0 = scan and scale bar agree).
Metrics per scan: IoU, precision (share of the draft inside the map passage), recall (share of the map covered).
With several scans per cave each is fitted on its own, so recall is partial.

Limits: the map may have been drafted from the same scan (config 'provenance'); then agreement shows the draft
reproduces a drafter's interpretation, not independent survey accuracy. Outputs name caves: keep them private.
"""
import argparse, json, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from scipy.signal import fftconvolve
import matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from cavemap.io import load_points, voxel_downsample
from cavemap.outline import plan_outlines


def disk(r):
    y, x = np.ogrid[-r:r + 1, -r:r + 1]
    return x * x + y * y <= r * r


def _filled(ink_m, close_px, open_px, keep_frac):
    m = ndi.binary_closing(np.pad(ink_m, close_px), disk(close_px))[close_px:-close_px, close_px:-close_px]
    m = ndi.binary_fill_holes(m)
    m = ndi.binary_opening(m, disk(open_px))
    lab, n = ndi.label(m)
    if n == 0:
        return m
    sizes = ndi.sum(m, lab, range(1, n + 1))
    keep = np.flatnonzero(sizes >= keep_frac * sizes.max()) + 1
    return np.isin(lab, keep)


def map_mask(img_path, crop, exclude, ink=128, open_px=5, keep_frac=0.15, radii=(3, 5, 8, 12, 16), settle=0.85):
    """Hand-drawn walls have small gaps (dashed continuations, symbol breaks) that leak a flood fill. Seal them
    with the smallest closing radius whose filled area reaches `settle` of the largest radius's area."""
    g = np.asarray(Image.open(img_path).convert("L")).astype(np.uint8).copy()
    for x0, y0, x1, y1 in exclude:
        g[y0:y1, x0:x1] = 255
    x0, y0, x1, y1 = crop
    ink_m = g[y0:y1, x0:x1] < ink
    masks = [_filled(ink_m, r, open_px, keep_frac) for r in radii]
    top = masks[-1].sum()
    return next(m for m in masks if m.sum() >= settle * top)


def rasterize(polys, px_per_m, angle_deg=0.0, mirror=False, pad=4):
    """Even-odd fill of polygons (metres) into a mask at px_per_m, rotated about the origin."""
    if not polys:
        return np.zeros((1, 1), bool)
    a = np.deg2rad(angle_deg); R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    pp = []
    for P in polys:
        Q = np.asarray(P, float)[:, :2].copy()
        if mirror:
            Q[:, 0] = -Q[:, 0]
        pp.append(Q @ R.T * px_per_m)
    allp = np.vstack(pp); lo = allp.min(0) - pad; hi = allp.max(0) + pad
    W, H = (hi - lo).astype(int) + 1
    out = np.zeros((H, W), bool)
    for Q in pp:
        im = Image.new("1", (W, H), 0)
        q = Q - lo
        ImageDraw.Draw(im).polygon([(float(x), float(H - 1 - y)) for x, y in q], fill=1)  # y up -> image rows down
        out ^= np.asarray(im, bool)
    return out


def best_shift(M, D):
    """Translation of D inside M maximising overlap. Returns (overlap, (row, col)) of D's top-left in padded M."""
    ph, pw = D.shape
    Mp = np.pad(M.astype(np.float32), ((ph, ph), (pw, pw)))
    c = fftconvolve(Mp, D[::-1, ::-1].astype(np.float32), mode="valid")
    k = np.unravel_index(np.argmax(c), c.shape)
    return float(c[k]), k, Mp.shape


def score(M, D, k):
    ph, pw = D.shape
    Mp = np.pad(M, ((ph, ph), (pw, pw)))
    Dp = np.zeros_like(Mp); Dp[k[0]:k[0] + ph, k[1]:k[1] + pw] = D
    inter = np.logical_and(Mp, Dp).sum(); union = np.logical_or(Mp, Dp).sum()
    return dict(iou=inter / union, precision=inter / max(Dp.sum(), 1), recall=inter / max(Mp.sum(), 1)), Mp, Dp


def fit(M, polys, px_per_m, scales=(1.0,), mirrors=(False, True), step=2.0):
    best = None
    for s in scales:
        for mirror in mirrors:
            for ang in np.arange(0, 360, step):
                D = rasterize(polys, px_per_m * s, ang, mirror)
                if D.shape[0] >= 3 * M.shape[0] + 3 or D.shape[1] >= 3 * M.shape[1] + 3:
                    continue
                ov, k, _ = best_shift(M, D)
                iou = ov / (M.sum() + D.sum() - ov)  # raw overlap would favour larger scales
                if best is None or iou > best[0]:
                    best = (iou, s, mirror, ang)
    _, s, mirror, ang = best
    top = None
    for a in np.arange(ang - 1.5, ang + 1.51, 0.5):
        D = rasterize(polys, px_per_m * s, a, mirror)
        ov, k, _ = best_shift(M, D)
        met, Mp, Dp = score(M, D, k)
        if top is None or met["iou"] > top[0]["iou"]:
            top = (met, dict(scale_ratio=s, mirror=mirror, angle_deg=float(a)), Mp, Dp)
    return top


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(ROOT / "data/private/maps/maps.json"))
    ap.add_argument("--scans", default=str(ROOT / "data/private/ian/scans"))
    ap.add_argument("--out", default=str(ROOT / "data/processed/map_eval"))
    ap.add_argument("--only", default=None, help="comma-separated config keys")
    ap.add_argument("--layer", default="auto", choices=["auto", "walls", "extent"],
                    help="auto: walls, or the max extent when no walls are drawn (vertical pits)")
    a = ap.parse_args()
    cfg = json.loads(Path(a.config).read_text()); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    keys = [k for k in cfg if not k.startswith("_")]
    if a.only:
        keys = [k for k in keys if k in a.only.split(",")]
    results = {}
    for key in keys:
        c = cfg[key]
        M = map_mask(Path(a.config).parent / c["image"], c["crop"], c["exclude"])
        for scan in c["scans"]:
            t = time.time()
            cache = out / (Path(scan).stem + "_ds05.npy")
            if cache.exists():
                p = np.load(cache)
            else:
                p = load_points(str(Path(a.scans) / scan)); p = voxel_downsample(p - p.min(0), 0.05); np.save(cache, p)
            po = plan_outlines(p, cell=0.1)
            layer = a.layer if a.layer != "auto" else ("walls" if po.walls else "extent")
            polys = po.walls if layer == "walls" else po.extent
            met, pose, Mp, Dp = fit(M, polys, c["px_per_m"])
            free, fpose, _, _ = fit(M, polys, c["px_per_m"], scales=np.round(np.arange(0.7, 1.41, 0.1), 2),
                                   mirrors=(pose["mirror"],), step=4.0)
            r = dict(cave=key, scan=scan, provenance=c["provenance"], layer=layer,
                     **{k: round(float(v), 3) for k, v in met.items()}, **pose,
                     free_scale_ratio=fpose["scale_ratio"], free_scale_iou=round(float(free["iou"]), 3),
                     seconds=round(time.time() - t, 1))
            results[f"{key}/{scan}"] = r; print(json.dumps(r), flush=True)
            rgb = np.full(Mp.shape + (3,), 255, np.uint8)
            rgb[Mp & ~Dp] = (170, 170, 170); rgb[Dp & ~Mp] = (220, 40, 90); rgb[Mp & Dp] = (40, 40, 40)
            ys, xs = np.nonzero(Mp | Dp)
            Image.fromarray(rgb[ys.min():ys.max() + 1, xs.min():xs.max() + 1]).save(out / f"{key}__{Path(scan).stem}_{layer}.png")
    (out / f"results_{a.layer}.json").write_text(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
