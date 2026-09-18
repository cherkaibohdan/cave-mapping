"""Exports: CSV stations, Survex .svx centerline, SVG plan map, PNG figures."""
from __future__ import annotations

from pathlib import Path

import numpy as np

from .sections import Section


def stations_csv(path: Path, centerline: np.ndarray, sections: list[Section]) -> None:
    by_station = {s.station: s for s in sections}
    lines = ["station,x,y,z,width_m,height_m,left_m,right_m,floor_m,ceiling_m,area_m2"]
    for i, c in enumerate(centerline):
        s = by_station.get(i)
        if s is None:
            lines.append(f"{i},{c[0]:.3f},{c[1]:.3f},{c[2]:.3f},,,,,,,")
        else:
            lines.append(
                f"{i},{c[0]:.3f},{c[1]:.3f},{c[2]:.3f},{s.width:.2f},{s.height:.2f},"
                f"{-s.left_wall:.2f},{s.right_wall:.2f},{-s.floor:.2f},{s.ceiling:.2f},{s.area:.2f}"
            )
    Path(path).write_text("\n".join(lines) + "\n")


def survex(path: Path, centerline: np.ndarray, sections: list[Section], name: str = "scan") -> None:
    """Write a Survex .svx file: legs between consecutive stations as tape/compass/clino,
    plus LRUD passage dimensions from the cross-sections. Opens directly in Aven/Survex
    and imports into Therion, so a surveyor can compare against their own data."""
    by_station = {s.station: s for s in sections}
    out = [f"*begin {name}", "*units tape metres", "*units compass clino degrees",
           "*data normal from to tape compass clino", ""]
    for i in range(len(centerline) - 1):
        a, b = centerline[i], centerline[i + 1]
        d = b - a
        tape = np.linalg.norm(d)
        if tape < 1e-6:
            continue
        compass = (np.degrees(np.arctan2(d[0], d[1])) + 360) % 360  # bearing from north (y), clockwise
        clino = np.degrees(np.arcsin(np.clip(d[2] / tape, -1, 1)))
        out.append(f"{i} {i+1} {tape:.2f} {compass:.1f} {clino:.1f}")
    out += ["", "*data passage station left right up down"]
    for i in range(len(centerline)):
        s = by_station.get(i)
        if s is None:
            continue
        out.append(f"{i} {-s.left_wall:.2f} {s.right_wall:.2f} {s.ceiling:.2f} {-s.floor:.2f}")
    out += [f"*end {name}", ""]
    Path(path).write_text("\n".join(out))


def svg_plan(path: Path, centerline: np.ndarray, left: np.ndarray, right: np.ndarray,
             sections: list[Section], scale_px_per_m: float = 10.0, section_every: int = 5) -> None:
    """Plan-view SVG: walls, centerline, stations, and small inset cross-sections. Editable in Inkscape."""
    allpts = np.vstack([centerline[:, :2], left, right])
    mn = allpts.min(axis=0) - 5
    mx = allpts.max(axis=0) + 5

    def T(p):  # world (x east, y north) -> svg (x right, y down)
        return (p[0] - mn[0]) * scale_px_per_m, (mx[1] - p[1]) * scale_px_per_m

    w, h = (mx - mn) * scale_px_per_m
    poly = lambda arr: " ".join(f"{T(p)[0]:.1f},{T(p)[1]:.1f}" for p in arr)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}">',
           '<rect width="100%" height="100%" fill="white"/>',
           '<g id="walls" fill="none" stroke="black" stroke-width="1.5">',
           f'<polyline points="{poly(left)}"/>', f'<polyline points="{poly(right)}"/>', "</g>",
           f'<polyline id="centerline" points="{poly(centerline[:, :2])}" fill="none" stroke="red" stroke-width="0.8" stroke-dasharray="4,3"/>',
           '<g id="stations" fill="red">']
    for i, c in enumerate(centerline):
        x, y = T(c[:2])
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.5"/>')
        if i % section_every == 0:
            svg.append(f'<text x="{x+3:.1f}" y="{y-3:.1f}" font-size="8" font-family="sans-serif">{i}</text>')
    svg.append("</g>")
    # inset cross-sections drawn beside their station, same scale
    svg.append('<g id="cross-sections" fill="none" stroke="#333" stroke-width="0.8">')
    for s in sections:
        if s.station % section_every:
            continue
        x0, y0 = T(s.center[:2])
        ox = x0 + (s.right_wall + 3) * scale_px_per_m
        pts2 = s.local2d
        # order points by angle around centroid for a closed-ish outline
        cen = pts2.mean(axis=0)
        ang = np.arctan2(pts2[:, 1] - cen[1], pts2[:, 0] - cen[0])
        order = np.argsort(ang)
        d = " ".join(f"{ox + p[0]*scale_px_per_m:.1f},{y0 - p[1]*scale_px_per_m:.1f}" for p in pts2[order][::max(1, len(order)//120)])
        svg.append(f'<polygon points="{d}"/>')
        svg.append(f'<text x="{ox:.1f}" y="{y0 + (s.height/2+1)*scale_px_per_m:.1f}" font-size="7" font-family="sans-serif" fill="#333" stroke="none">{s.width:.1f}w x {s.height:.1f}h</text>')
    svg.append("</g>")
    svg.append(f'<text x="10" y="{h-10:.0f}" font-size="10" font-family="sans-serif">scale: {scale_px_per_m:.0f} px/m. Draft generated from point cloud; verify before use.</text>')
    svg.append("</svg>")
    Path(path).write_text("\n".join(svg))


def survex_network(path: Path, net, name: str = "scan") -> None:
    """Survex file for a branching network. Junction stations J<k> are shared between branches, so the
    legs form one connected survey. Dead ends are ordinary stations."""
    out = [f"*begin {name}", "*units tape metres", "*units compass clino degrees",
           "*data normal from to tape compass clino", ""]
    for b in net.branches:
        names = []
        for i in range(len(b.xyz)):
            if i == 0 and b.start_key != "end":
                names.append(f"J{b.start_key}")
            elif i == len(b.xyz) - 1 and b.end_key != "end":
                names.append(f"J{b.end_key}")
            else:
                names.append(f"{b.name}.{i}")
        out.append(f"; branch {b.name}: {b.start_key} -> {b.end_key}, {len(b.xyz)} stations")
        for i in range(len(b.xyz) - 1):
            a, c = b.xyz[i], b.xyz[i + 1]
            d = c - a
            tape = np.linalg.norm(d)
            if tape < 1e-6:
                continue
            compass = (np.degrees(np.arctan2(d[0], d[1])) + 360) % 360
            clino = np.degrees(np.arcsin(np.clip(d[2] / tape, -1, 1)))
            out.append(f"{names[i]} {names[i+1]} {tape:.2f} {compass:.1f} {clino:.1f}")
        out.append("")
    out += [f"*end {name}", ""]
    Path(path).write_text("\n".join(out))
