#!/usr/bin/env python3
"""Export bound review decisions and manual symbols as an editable SVG.

Usage: .venv/bin/python scripts/export_reviewed_map.py DRAFT_DIR REVIEW.json OUT_DIR [--therion]
The source draft remains unchanged. This is a cartographic export, not an
independent survey validation or navigation approval.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from cavemap.map_editing import export_reviewed_svg
from cavemap.validation import inspect_draft, pipeline_fingerprint


def read_json(path, max_bytes=10 * 1024 * 1024):
    if path.stat().st_size > max_bytes:
        raise ValueError(f'{path.name} exceeds the JSON size limit')
    def invalid(value):
        raise ValueError(f'Non-finite JSON number: {value}')
    return json.loads(path.read_text(), parse_constant=invalid)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def export(draft, review_path, output, *, therion=False):
    draft, review_path, output = map(Path, (draft, review_path, output))
    if output.exists() or output.is_symlink():
        raise ValueError('Choose a new output directory to preserve earlier reviews')
    integrity = inspect_draft(draft)
    if integrity['status'] == 'blocked' or integrity['artifact_integrity'] != 'matched':
        raise ValueError('Source draft integrity or declared control validation failed')
    manifest = read_json(draft / 'manifest.json')
    features = read_json(draft / 'features.json')
    review = read_json(review_path)
    # The helper validates all source/draft/feature/config bindings and the
    # whole review before any output is created; partial imports cannot leak.
    svg = export_reviewed_svg((draft / 'draft.svg').read_text(), features, manifest, review)
    # Persist the same validated, normalized decisions embedded in the SVG.
    # In particular, never carry a caller's unverified "complete" flag forward.
    metadata = ET.fromstring(svg).find('{http://www.w3.org/2000/svg}metadata')
    if metadata is None or metadata.get('data-terra-review') != 'terra-review-2':
        raise ValueError('Reviewed SVG is missing normalized review metadata')
    review = json.loads(metadata.text)
    native = None
    if therion:
        from cavemap.therion_drawing import export_therion_drawing
        section_path = draft / 'sections.json'
        if section_path.stat().st_size > 32 * 1024 * 1024:
            raise ValueError('sections.json exceeds the native section size limit')
        native = export_therion_drawing((draft / 'draft.svg').read_text(), features, manifest, review,
                                        sections_text=section_path.read_text())
    output.mkdir(parents=True, exist_ok=False)
    (output / 'reviewed.svg').write_text(svg)
    (output / 'review.json').write_text(json.dumps(review, indent=2, allow_nan=False) + '\n')
    names = ['reviewed.svg', 'review.json']
    if native is not None:
        (output / 'reviewed.th2').write_text(native['th2'])
        (output / 'therion-report.json').write_text(json.dumps(native['report'], indent=2, allow_nan=False) + '\n')
        (output / 'thconfig').write_text(native['thconfig'])
        names += ['reviewed.th2', 'therion-report.json', 'thconfig']
    report = {'schema': 'terra-reviewed-map-1', 'status': 'cartographic_review_export',
              'navigation': 'not_validated', 'independent_survey_accuracy': 'unvalidated',
              'source_sha256': manifest['source_sha256'],
              'source_manifest_sha256': sha(draft / 'manifest.json'),
              'exporter_sha256': sha(Path(__file__)),
              'export_pipeline_sha256': pipeline_fingerprint(),
              'scope': 'Feature decisions and manual annotations only; geometry and field acceptance require separate review.',
              'outputs': {name: sha(output / name) for name in names}}
    if native is not None:
        report['native_cartography'] = native['report']
    (output / 'manifest.json').write_text(json.dumps(report, indent=2) + '\n')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('draft', type=Path)
    parser.add_argument('review', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('--therion', action='store_true', help='also export an editable, unattached Therion drawing')
    args = parser.parse_args()
    try:
        report = export(args.draft, args.review, args.out, therion=args.therion)
    except (ValueError, OSError) as error:
        parser.exit(2, f'Cannot export reviewed map: {error}\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
