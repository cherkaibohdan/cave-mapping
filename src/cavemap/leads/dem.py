"""Bare-earth elevation rasters from the public USGS 3DEP ImageServer.

No API key is needed. The service is queried with `exportImage`, which resamples
the seamless 3DEP mosaic (1 m where flown, otherwise 1/3 arc-second ~ 10 m) onto
the grid we ask for. We request float32 GeoTIFF so we get real elevations in
metres rather than a shaded picture, and we choose the pixel counts so that a
cell is square on the ground.
"""

from __future__ import annotations

import io
import json
import struct
import urllib.error
import urllib.parse
import urllib.request
import zlib
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Tuple

import numpy as np
import tifffile

from .geo import BBox

USGS_3DEP_IMAGESERVER = (
    "https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer"
)

# Raster functions the service actually publishes (verified against
# .../ImageServer/rasterFunctionInfos?f=json on 2026-09-30).
HILLSHADE_RULES: Dict[str, str] = {
    "multidirectional": "Hillshade Multidirectional",
    "gray": "Hillshade Gray",
    "tinted": "Hillshade Elevation Tinted",
    "slope": "Slope Map",
    "contour": "Contour 25",
}

# 3DEP marks voids with a large negative float rather than a nodata tag.
NODATA_BELOW = -1.0e10


class DemUnavailable(RuntimeError):
    """Raised when 3DEP cannot be reached or returns no usable elevation."""


@dataclass
class DemGrid:
    """An elevation raster in geographic coordinates. Row 0 is the north edge."""

    elev: np.ndarray           # float32, metres, NaN where nodata
    bbox: BBox
    cell_m: float              # ground size of one cell, metres (square)
    source: str = "USGS 3DEP ImageServer"
    fetched_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    @property
    def shape(self) -> Tuple[int, int]:
        return self.elev.shape

    def lonlat_of(self, row, col):
        """Centre coordinate of a cell (row, col); fractional indices allowed."""
        h, w = self.elev.shape
        lon_span = self.bbox.east - self.bbox.west
        lat_span = self.bbox.north - self.bbox.south
        lon = self.bbox.west + (np.asarray(col, dtype=float) + 0.5) * lon_span / w
        lat = self.bbox.north - (np.asarray(row, dtype=float) + 0.5) * lat_span / h
        return lon, lat

    def rowcol_of(self, lon: float, lat: float) -> Tuple[int, int]:
        h, w = self.elev.shape
        col = int((lon - self.bbox.west) / (self.bbox.east - self.bbox.west) * w)
        row = int((self.bbox.north - lat) / (self.bbox.north - self.bbox.south) * h)
        return max(0, min(h - 1, row)), max(0, min(w - 1, col))

    def valid(self) -> np.ndarray:
        return np.isfinite(self.elev)

    def stats(self) -> Dict[str, float]:
        v = self.elev[self.valid()]
        if v.size == 0:
            return {"min_m": float("nan"), "max_m": float("nan"), "relief_m": float("nan")}
        return {
            "min_m": float(v.min()),
            "max_m": float(v.max()),
            "relief_m": float(v.max() - v.min()),
        }


def _grid_size(bbox: BBox, cell_m: float, max_pixels: int) -> Tuple[int, int, float]:
    """Pixel counts giving square ground cells, capped at max_pixels per side."""
    width_m, height_m = bbox.size_meters
    w = max(8, int(round(width_m / cell_m)))
    h = max(8, int(round(height_m / cell_m)))
    scale = max(w / max_pixels, h / max_pixels, 1.0)
    if scale > 1.0:
        w = max(8, int(w / scale))
        h = max(8, int(h / scale))
        cell_m = cell_m * scale
    return w, h, cell_m


def _http_get(url: str, params: Dict[str, str], timeout: float) -> bytes:
    query = urllib.parse.urlencode(params)
    request = urllib.request.Request(
        f"{url}?{query}", headers={"User-Agent": "terra-lead-review/0.1 (prototype)"}
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.read()
    except (urllib.error.URLError, TimeoutError, OSError) as exc:  # pragma: no cover - network
        raise DemUnavailable(f"3DEP request failed: {exc}") from exc


def fetch_dem(
    bbox: BBox,
    cell_m: float = 3.0,
    max_pixels: int = 900,
    timeout: float = 120.0,
    service_url: str = USGS_3DEP_IMAGESERVER,
) -> DemGrid:
    """Download a bare-earth elevation grid covering `bbox`.

    `cell_m` is the requested ground resolution. 3DEP resamples to whatever we
    ask for, so asking finer than the underlying survey adds no real detail;
    2-5 m is a sensible range for hunting sinkholes on a ranch.
    """
    w, h, cell_m = _grid_size(bbox, cell_m, max_pixels)
    params = {
        "bbox": ",".join(f"{v:.8f}" for v in bbox.as_tuple()),
        "bboxSR": "4326",
        "imageSR": "4326",
        "size": f"{w},{h}",
        "format": "tiff",
        "pixelType": "F32",
        "interpolation": "RSP_BilinearInterpolation",
        "f": "image",
    }
    payload = _http_get(f"{service_url}/exportImage", params, timeout)
    if payload[:2] not in (b"II", b"MM"):
        head = payload[:400].decode("utf-8", "replace")
        raise DemUnavailable(f"3DEP returned no raster: {head}")
    array = tifffile.imread(io.BytesIO(payload))
    if array.ndim == 3:
        array = array[..., 0]
    elev = np.asarray(array, dtype=np.float32)
    elev[elev < NODATA_BELOW] = np.nan
    if not np.isfinite(elev).any():
        raise DemUnavailable("3DEP returned an all-nodata tile for this area")
    return DemGrid(elev=elev, bbox=bbox, cell_m=cell_m)


def save_dem(grid: DemGrid, path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(
        path,
        elev=grid.elev,
        bbox=np.array(grid.bbox.as_tuple(), dtype=float),
        cell_m=np.array([grid.cell_m], dtype=float),
        meta=np.array([json.dumps({"source": grid.source, "fetched_at": grid.fetched_at})]),
    )
    return path


def load_dem(path) -> DemGrid:
    with np.load(Path(path), allow_pickle=False) as data:
        bbox = BBox(*[float(v) for v in data["bbox"]])
        meta = json.loads(str(data["meta"][0])) if "meta" in data else {}
        return DemGrid(
            elev=np.asarray(data["elev"], dtype=np.float32),
            bbox=bbox,
            cell_m=float(data["cell_m"][0]),
            source=meta.get("source", "unknown"),
            fetched_at=meta.get("fetched_at", ""),
        )


# --- local shaded relief, so the review panel still shows terrain offline ----

def _shade(elev: np.ndarray, cell_m: float, azimuth_deg: float, altitude_deg: float) -> np.ndarray:
    fill = float(np.nanmedian(elev)) if np.isfinite(elev).any() else 0.0
    z = np.nan_to_num(elev, nan=fill)
    dzdy, dzdx = np.gradient(z.astype(np.float64), cell_m, cell_m)
    slope = np.arctan(np.hypot(dzdx, dzdy))
    aspect = np.arctan2(-dzdy, dzdx)
    az = np.radians(360.0 - azimuth_deg + 90.0)
    alt = np.radians(altitude_deg)
    shaded = np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect)
    return np.clip(shaded, 0.0, 1.0)


def hillshade_array(
    elev: np.ndarray, cell_m: float, vertical_exaggeration: float = 2.0
) -> np.ndarray:
    """Multi-directional shaded relief as uint8, computed locally from the DEM."""
    z = elev * float(vertical_exaggeration)
    stack = [
        _shade(z, cell_m, azimuth, altitude)
        for azimuth, altitude in ((315, 45), (225, 60), (45, 60), (135, 45))
    ]
    shaded = np.mean(stack, axis=0)
    shaded = 0.15 + 0.85 * shaded
    return (np.clip(shaded, 0, 1) * 255).astype(np.uint8)


def _png_chunk(kind: bytes, payload: bytes) -> bytes:
    return (
        struct.pack(">I", len(payload))
        + kind
        + payload
        + struct.pack(">I", zlib.crc32(kind + payload) & 0xFFFFFFFF)
    )


def _encode_png_gray(gray: np.ndarray) -> bytes:
    """Minimal 8-bit greyscale PNG encoder; avoids a Pillow dependency."""
    h, w = gray.shape
    raw = b"".join(b"\x00" + gray[row].tobytes() for row in range(h))
    return (
        b"\x89PNG\r\n\x1a\n"
        + _png_chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0))
        + _png_chunk(b"IDAT", zlib.compress(raw, 6))
        + _png_chunk(b"IEND", b"")
    )


def _encode_png_rgb(rgb: np.ndarray) -> bytes:
    """Minimal 8-bit RGB PNG encoder."""
    h, w, _ = rgb.shape
    raw = b"".join(b"\x00" + rgb[row].tobytes() for row in range(h))
    return (
        b"\x89PNG\r\n\x1a\n"
        + _png_chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
        + _png_chunk(b"IDAT", zlib.compress(raw, 6))
        + _png_chunk(b"IEND", b"")
    )


def hillshade_png(grid: DemGrid, vertical_exaggeration: float = 2.0) -> bytes:
    return _encode_png_gray(hillshade_array(grid.elev, grid.cell_m, vertical_exaggeration))


def candidate_chip_png(
    grid: DemGrid,
    depth: np.ndarray,
    lon: float,
    lat: float,
    span_m: float = 120.0,
    out_px: int = 360,
) -> bytes:
    """A close-up of one candidate: shaded relief with the depression tinted.

    At map zoom the hollow a caver has to judge is only a few pixels across, so
    the review panel gets its own enlarged view straight from the DEM, with the
    closed-depression cells shaded blue by depth and the pin at the centre.
    """
    row, col = grid.rowcol_of(lon, lat)
    half = max(6, int(round(span_m / grid.cell_m / 2)))
    r0, r1 = max(0, row - half), min(grid.elev.shape[0], row + half + 1)
    c0, c1 = max(0, col - half), min(grid.elev.shape[1], col + half + 1)
    window = grid.elev[r0:r1, c0:c1]
    window_depth = depth[r0:r1, c0:c1]
    if window.size == 0:
        return _encode_png_rgb(np.zeros((8, 8, 3), dtype=np.uint8))

    shaded = hillshade_array(window, grid.cell_m, vertical_exaggeration=2.5).astype(np.float32)
    # Stretch the local contrast: a small window of gentle terrain otherwise
    # renders almost flat white and the operator cannot see the hollow.
    low, high = np.percentile(shaded, [2, 98])
    if high - low > 1e-6:
        shaded = np.clip((shaded - low) / (high - low), 0.0, 1.0) * 235.0 + 10.0
    rgb = np.repeat(shaded[:, :, None], 3, axis=2)

    peak = float(window_depth.max()) if window_depth.size else 0.0
    if peak > 0.05:
        weight = np.clip(window_depth / peak, 0.0, 1.0)[:, :, None]
        tint = np.array([70.0, 150.0, 235.0], dtype=np.float32)
        rgb = rgb * (1.0 - 0.55 * weight) + tint * (0.55 * weight)

    zoom = max(1, int(round(out_px / max(rgb.shape[0], rgb.shape[1]))))
    if zoom > 1:
        rgb = np.repeat(np.repeat(rgb, zoom, axis=0), zoom, axis=1)

    # Cross hair on the deepest cell, which is where the pin sits.
    cy = int((row - r0) * zoom + zoom // 2)
    cx = int((col - c0) * zoom + zoom // 2)
    height, width = rgb.shape[:2]
    for offset in range(6, 14):
        for dy, dx in ((offset, 0), (-offset, 0), (0, offset), (0, -offset)):
            y, x = cy + dy, cx + dx
            if 0 <= y < height and 0 <= x < width:
                rgb[y, x] = (255, 255, 255)
    return _encode_png_rgb(np.clip(rgb, 0, 255).astype(np.uint8))


def usgs_tile_template(rule: str = "multidirectional") -> str:
    """exportImage template used by the browser as a Leaflet tile source."""
    rendering = json.dumps({"rasterFunction": HILLSHADE_RULES.get(rule, rule)})
    return (
        f"{USGS_3DEP_IMAGESERVER}/exportImage?bbox={{bbox}}&bboxSR=3857&imageSR=3857"
        f"&size=256,256&format=png32&transparent=true"
        f"&renderingRule={urllib.parse.quote(rendering)}&f=image"
    )
