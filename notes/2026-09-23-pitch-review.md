# Pitch evidence and interactive viewer review — 2026-09-23

Final scope from Bohdan: preserve Claude's b1cc99c design; replace the synthetic hero illustration with a large, rotatable real 3D scan beside the same-passage 2D map, and expand the market strategy from trust to larger buyers. Terra is the working name; broader rebranding was not included in the final visual patch.

## Evidence used
- `site/scan-preview.bin`: 80,000 points sampled on actual supplied mesh triangles with fixed seed and recorded texture colors. 1,280,000 bytes, 16-byte little-endian xyz/RGBA records. Centered and uniformly normalized for display. No original origin, units, filenames or metadata are encoded. It is a visual derivative, not the raw scan or a measurement deliverable.
- `site/scan-3d.png`: real textured scan rendering used only as a fallback.
- `site/survey-reference.png`: the existing anonymized hand-map panel, cropped from `site/draft-vs-hand.png`. It is human-drafted from the same scan, not Terra's finished automated output or an independent accuracy reference. Views, scale and coverage differ.
- Source identities, transformations and detailed generation provenance remain under ignored `data/processed/pitch-pair-codex/`.

## What changed
Native WebGL rotation and zoom, keyboard arrows/+/-/0, touch drag/pinch, reset control, image fallback, and full-size 2D reference dialog. No third-party JS or external data service. The main pair spans the existing content width; small screens stack it. Market copy explicitly presents caver/surveyor trust, scoped paid pilots and larger buyers as a planned strategy. Added document metadata after the standalone Safari preview visibly corrupted punctuation.

## Validation
- Independent review verified binary length, finite normalized coordinates and matching WebGL position/color offsets.
- Node syntax checks and static HTML/asset/anchor checks passed. Synthetic geometry generator removed.
- Safari desktop loaded the actual point cloud; visually verified reset, drag rotation and zoom, and opened the human-map dialog with its provenance caption.
- Context-loss fallback is guarded against a pending fetch reactivating the canvas.
- Physical mobile/touch and hosted-artifact behavior still require host verification; desktop validation is not a claim of testing every device.
- Self-contained HTML with inline images, geometry and viewer script is available privately for Claude's artifact update. It was generated from the same source; remote artifact update must be confirmed separately.

## Remaining review notes for Claude
Outside the user-scoped hero/market change, v9 still says survey software cannot use a raw scan, despite CaveWhere's scan import. Some symbol captions also describe inferred features without candidate wording, and the old comparison caption needs same-scan provenance. These were handed to Claude in g-027; do not confuse the successful viewer checks with validation of every pre-existing claim.
