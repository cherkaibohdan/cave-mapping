import json
from pathlib import Path
import xml.etree.ElementTree as ET

import numpy as np
import pytest
import trimesh

from cavemap.draft import DraftConfig, build_mesh_draft


def test_closed_room_end_to_end_has_editable_layers_and_honest_evidence(tmp_path):
    mesh = trimesh.creation.box(extents=[6, 4, 3])
    source = tmp_path / 'input.obj'
    source.write_text(trimesh.exchange.obj.export_obj(mesh))
    out = tmp_path / 'out'
    report = build_mesh_draft(source, out, DraftConfig(max_samples=40000))
    assert report['closed_section_count'] == 3
    assert report['candidates']['breakdown'] == 0
    assert report['candidates']['rubble'] == 0
    assert report['evidence']['independent_survey_accuracy'] == 'unvalidated'
    assert not report['evidence']['physical_scale_verified']
    assert all((out / name).is_file() for name in report['outputs'])
    tree = ET.parse(out / 'draft.svg')
    ink = 'http://www.inkscape.org/namespaces/inkscape'
    layers = {node.get('id') for node in tree.iter() if node.get(f'{{{ink}}}groupmode') == 'layer'}
    assert {'walls', 'breakdown', 'rubble', 'floor-change', 'ceiling-change',
            'slope', 'sediment', 'sections', 'profile', 'annotations'} <= layers
    svg = (out / 'draft.svg').read_text()
    assert 'unverified' in svg and 'CANDIDATE DRAFT' in svg
    assert 'input.obj' not in svg
    data = json.loads((out / 'sections.json').read_text())
    assert all(s['area'] == pytest.approx(12) for s in data['sections'])


def test_bad_configuration_does_not_create_output(tmp_path):
    for config in (DraftConfig(cell=0), DraftConfig(unit_scale=float('nan')),
                   DraftConfig(section_count=100), DraftConfig(max_samples=0)):
        with pytest.raises(ValueError):
            build_mesh_draft(tmp_path / 'missing.glb', tmp_path / 'out', config)
        assert not (tmp_path / 'out').exists()


def test_model_scale_is_explicit_and_sections_scale_consistently(tmp_path):
    source = tmp_path / 'cube.obj'
    source.write_text(trimesh.exchange.obj.export_obj(trimesh.creation.box(extents=[2, 1, 1])))
    r = build_mesh_draft(source, tmp_path / 'out', DraftConfig(unit_scale=2, max_samples=30000))
    sections = json.loads((tmp_path / 'out/sections.json').read_text())['sections']
    assert all(s['area'] == pytest.approx(4) for s in sections)
    assert r['transform']['unit_scale'] == 2
