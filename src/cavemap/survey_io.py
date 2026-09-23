"""Read existing cave survey data so scans can be registered to it.

Supported now: Survex .svx (normal data: from to tape compass clino, with *units and *data lines),
and plain CSV of station coordinates (name,x,y,z). Compass .dat and Walls .srv are next.
Coordinates are computed by a simple forward traverse from the first station at the origin, or from
*fix lines when present. No loop closure: for registration we only need consistent relative
positions; cavern's closed coordinates can be loaded via CSV export when available.

Parser contract for .svx: commands that change station identity or geometry and are not implemented
here (*equate, *declination, *include, *calibrate, *cs, ...) raise NotImplementedError naming the
command and line, rather than being silently skipped. Station names are lowercased, matching Survex's
default `*case tolower` (https://survex.com/docs/manual/datafile.htm#case); names are qualified with their
*begin prefixes (e.g. `sub.1`). Stations that cannot be connected to the first fixed/initial station raise
ValueError unless allow_disconnected=True.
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


# Survex *units: metres per length unit, degrees per angle unit (mils is Survex's alias for grads).
LENGTH_UNITS = {"metres": 1.0, "meters": 1.0, "metric": 1.0, "feet": 0.3048, "yards": 0.9144}
ANGLE_UNITS = {"degrees": 1.0, "degs": 1.0, "grads": 0.9, "mils": 0.9, "minutes": 1 / 60, "percent": None,
               "percentage": None, "quadrants": None}
QUANTITY = {"tape": "tape", "length": "tape", "compass": "compass", "bearing": "compass",
            "clino": "clino", "gradient": "clino"}
# Quantities the reader does not use for normal-style legs; their units may be set but have no effect.
OTHER_QUANTITIES = {"backtape", "backlength", "backcompass", "backbearing", "backclino", "backgradient",
                    "counter", "count", "depth", "dx", "dy", "dz", "northing", "easting", "altitude",
                    "left", "right", "up", "down", "position", "declination"}
DEFAULT_UNITS = {"tape": (1.0, "metres"), "compass": (1.0, "degrees"), "clino": (1.0, "degrees")}
DEFAULT_COLS = ["from", "to", "tape", "compass", "clino"]
COL_ALIAS = {"length": "tape", "bearing": "compass", "gradient": "clino"}
# Commands that change station identity or geometry and are not implemented: fail loudly.
UNSUPPORTED = {"equate", "declination", "include", "case", "infer", "calibrate", "sd", "alias", "cs",
               "set", "prefix", "truncate"}
# Commands with no effect on station names or relative coordinates.
IGNORED = {"title", "date", "team", "instrument", "require", "ref", "flags", "export", "entrance",
           "solve", "copyright"}


def _unsupported(path, lineno, cmd, why="is not implemented by read_svx"):
    raise NotImplementedError(f"{path}:{lineno}: *{cmd} {why}; resolve coordinates with Survex "
                              "(cavern) and load them with read_station_csv instead")


def _parse_units(path, lineno, args, units):
    """Apply a *units command (`*units <quantities> [factor] <unit>` or `*units default`) in place."""
    if args == ["default"]:
        units.update(DEFAULT_UNITS)
        return
    qs = []
    while args and args[0] in QUANTITY.keys() | OTHER_QUANTITIES:
        qs.append(args.pop(0))
    factor = 1.0
    if len(args) == 2:
        factor = float(args.pop(0))
    if not qs or len(args) != 1:
        raise ValueError(f"{path}:{lineno}: cannot parse *units line")
    unit = args[0]
    if unit not in LENGTH_UNITS and unit not in ANGLE_UNITS:
        raise ValueError(f"{path}:{lineno}: unknown unit {unit!r}")
    for q in qs:
        q = QUANTITY.get(q)
        if q is None:
            continue
        if (q == "tape") != (unit in LENGTH_UNITS):
            raise ValueError(f"{path}:{lineno}: unit {unit!r} does not apply to {q}")
        if unit == "quadrants" or (unit in ("percent", "percentage") and q != "clino"):
            _unsupported(path, lineno, "units", f"{q} {unit} is not supported")
        units[q] = (factor, unit)


def _angle(value, factor_unit):
    factor, unit = factor_unit
    if unit in ("percent", "percentage"):
        return math.degrees(math.atan(value * factor / 100))
    return value * factor * ANGLE_UNITS[unit]


def read_svx(path: str | Path, allow_disconnected: bool = False) -> tuple[dict[str, np.ndarray], list[tuple[str, str, float]]]:
    """Return (station -> xyz, legs as (from, to, tape in metres)).

    Handles *data normal with column reordering (and passage/nosurvey, which are skipped), *units per
    quantity (tape/length, compass/bearing, clino/gradient; metres/feet/yards, degrees/grads/minutes,
    clino percent, optional factor), *fix, *begin/*end prefixes with settings saved and restored, and
    comments. Station names are lowercased (Survex default *case tolower). Unsupported geometry- or
    identity-bearing commands raise NotImplementedError naming the command and line.
    """
    legs = []
    fixes = {}
    prefix = []
    stack = []  # settings saved by *begin, restored by *end
    units = dict(DEFAULT_UNITS)
    cols = list(DEFAULT_COLS)
    mode = "normal"
    for lineno, raw in enumerate(Path(path).read_text(errors="ignore").splitlines(), 1):
        line = raw.split(";")[0].strip()
        if not line:
            continue
        if line.startswith("*"):
            parts = line[1:].split()
            cmd = parts[0].lower() if parts else ""
            args = [p.lower() for p in parts[1:]]
            if cmd == "begin":
                stack.append((dict(units), list(cols), mode))
                prefix.append(parts[1] if len(parts) > 1 else "")
            elif cmd == "end":
                if not stack:
                    raise ValueError(f"{path}:{lineno}: *end without matching *begin")
                units, cols, mode = stack.pop()
                prefix.pop()
            elif cmd == "units":
                _parse_units(path, lineno, args, units)
            elif cmd == "data":
                style = args[0] if args else "normal"
                if style == "default":
                    mode, cols = "normal", list(DEFAULT_COLS)
                elif style == "normal":
                    mode = "normal"
                    cols = [COL_ALIAS.get(c, c) for c in args[1:]] or list(DEFAULT_COLS)
                    if "newline" in cols:
                        _unsupported(path, lineno, "data", "with newline is not implemented by read_svx")
                elif style in ("passage", "nosurvey"):
                    mode = style  # no shots; lines are skipped
                else:
                    _unsupported(path, lineno, "data", f"style {style!r} is not implemented by read_svx")
            elif cmd == "fix":
                if len(parts) >= 5:
                    fixes[_full(prefix, parts[1])] = np.array([float(parts[2]), float(parts[3]),
                                                               float(parts[4])])
            elif cmd in IGNORED:
                pass
            elif cmd in UNSUPPORTED:
                _unsupported(path, lineno, cmd)
            else:
                _unsupported(path, lineno, cmd, "is not a command read_svx recognises")
            continue
        if mode != "normal":
            continue
        parts = line.split()
        if len(parts) < len([c for c in cols if c in ("from", "to", "tape", "compass", "clino")]):
            continue
        rec = dict(zip(cols, parts))
        try:
            frm, to = rec["from"], rec["to"]
            factor, unit = units["tape"]
            tape = float(rec["tape"]) * factor * LENGTH_UNITS[unit]
            comp = _angle(float(rec["compass"]), units["compass"]) if rec.get("compass", "-") != "-" else 0.0
            cl = rec.get("clino", "0")
            clino = {"up": 90.0, "u": 90.0, "down": -90.0, "d": -90.0, "level": 0.0, "-": 0.0}.get(cl.lower())
            clino = _angle(float(cl), units["clino"]) if clino is None else clino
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
    unresolved = sorted({n for a, b, *_ in legs for n in (a, b)} - set(coords))
    if unresolved and not allow_disconnected:
        raise ValueError(f"{len(unresolved)} station(s) not connected to the survey's first/fixed station: "
                         f"{', '.join(unresolved[:10])}{' ...' if len(unresolved) > 10 else ''}")
    return coords, [(a, b, t) for a, b, t, _, _ in legs]


def _full(prefix, name):
    full = ".".join([p for p in prefix if p] + [name]) if prefix else name
    return full.lower()


def _vec(tape, compass_deg, clino_deg):
    h = tape * math.cos(math.radians(clino_deg))
    return np.array([h * math.sin(math.radians(compass_deg)), h * math.cos(math.radians(compass_deg)),
                     tape * math.sin(math.radians(clino_deg))])
