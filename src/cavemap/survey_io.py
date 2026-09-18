"""Read existing cave survey data so scans can be registered to it.

Supported now: Survex .svx (normal data: from to tape compass clino, with *units and *data lines),
and plain CSV of station coordinates (name,x,y,z). Compass .dat and Walls .srv are next.
Coordinates are computed by a simple forward traverse from the first station at the origin, or from
*fix lines when present. No loop closure: for registration we only need consistent relative
positions; cavern's closed coordinates can be loaded via CSV export when available.
"""
from __future__ import annotations

import math
import re
from pathlib import Path

import numpy as np


def read_station_csv(path: str | Path) -> dict[str, np.ndarray]:
    out = {}
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.lower().startswith("name"):
            continue
        parts = [p.strip() for p in re.split(r"[,\s]+", line) if p.strip()]
        if len(parts) < 4:
            continue
        out[parts[0]] = np.array([float(parts[1]), float(parts[2]), float(parts[3])])
    return out


def read_svx(path: str | Path) -> tuple[dict[str, np.ndarray], list[tuple[str, str, float]]]:
    """Return (station -> xyz, legs as (from, to, tape)). Handles *data normal with column
    reordering, *units (metres/feet, degrees/grads), *fix, *begin/*end prefixes, and comments."""
    legs = []
    fixes = {}
    prefix = []
    cols = ["from", "to", "tape", "compass", "clino"]
    tape_scale = 1.0
    ang_scale = 1.0
    mode = "normal"
    for raw in Path(path).read_text(errors="ignore").splitlines():
        line = raw.split(";")[0].strip()
        if not line:
            continue
        low = line.lower()
        if low.startswith("*begin"):
            parts = line.split()
            prefix.append(parts[1] if len(parts) > 1 else "")
            continue
        if low.startswith("*end"):
            if prefix:
                prefix.pop()
            continue
        if low.startswith("*units"):
            parts = low.split()
            if "feet" in parts:
                tape_scale = 0.3048
            if "grads" in parts or "mils" in parts:
                ang_scale = 0.9
            continue
        if low.startswith("*data"):
            parts = low.split()
            mode = parts[1] if len(parts) > 1 else "normal"
            if mode == "normal" and len(parts) > 2:
                cols = parts[2:]
            continue
        if low.startswith("*fix"):
            parts = line.split()
            if len(parts) >= 5:
                fixes[_full(prefix, parts[1])] = np.array([float(parts[2]), float(parts[3]), float(parts[4])])
            continue
        if line.startswith("*"):
            continue
        if mode != "normal":
            continue
        parts = line.split()
        if len(parts) < len([c for c in cols if c in ("from", "to", "tape", "compass", "clino")]):
            continue
        rec = dict(zip(cols, parts))
        try:
            frm, to = rec["from"], rec["to"]
            tape = float(rec["tape"]) * tape_scale
            comp = float(rec["compass"]) * ang_scale if rec.get("compass", "-") not in ("-",) else 0.0
            cl = rec.get("clino", "0")
            clino = {"up": 90.0, "u": 90.0, "down": -90.0, "d": -90.0, "level": 0.0, "-": 0.0}.get(cl.lower())
            clino = float(cl) * ang_scale if clino is None else clino
        except (KeyError, ValueError):
            continue
        if frm in (".", "-") or to in (".", "-"):
            continue  # splay
        legs.append((_full(prefix, frm), _full(prefix, to), tape, comp, clino))

    # forward traverse
    coords: dict[str, np.ndarray] = dict(fixes)
    if not coords and legs:
        coords[legs[0][0]] = np.zeros(3)
    changed = True
    while changed:
        changed = False
        for frm, to, tape, comp, clino in legs:
            d = _vec(tape, comp, clino)
            if frm in coords and to not in coords:
                coords[to] = coords[frm] + d
                changed = True
            elif to in coords and frm not in coords:
                coords[frm] = coords[to] - d
                changed = True
    return coords, [(a, b, t) for a, b, t, _, _ in legs]


def _full(prefix, name):
    return ".".join([p for p in prefix if p] + [name]) if prefix else name


def _vec(tape, compass_deg, clino_deg):
    h = tape * math.cos(math.radians(clino_deg))
    return np.array([h * math.sin(math.radians(compass_deg)), h * math.cos(math.radians(compass_deg)),
                     tape * math.sin(math.radians(clino_deg))])
