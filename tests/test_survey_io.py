import math

import numpy as np
import pytest

from cavemap.survey_io import read_svx


def svx(tmp_path, text, **kw):
    p = tmp_path / "t.svx"
    p.write_text(text)
    return read_svx(p, **kw)


def test_tape_units_switch_back_to_metres(tmp_path):
    coords, legs = svx(tmp_path, "*units tape feet\n1 2 10 90 0\n*units tape metres\n2 3 10 90 0\n")
    assert coords["3"][0] == pytest.approx(3.048 + 10)
    assert [t for _, _, t in legs] == pytest.approx([3.048, 10])


def test_compass_grads_does_not_rescale_clino(tmp_path):
    coords, _ = svx(tmp_path, "*units compass grads\n1 2 10 100 45\n")
    assert coords["2"] == pytest.approx([10 / math.sqrt(2), 0, 10 / math.sqrt(2)], abs=1e-9)


def test_clino_units_factor_and_percent(tmp_path):
    coords, _ = svx(tmp_path, "*units length 2 feet\n*units gradient percent\n1 2 5 0 100\n")
    h = 5 * 2 * 0.3048
    assert coords["2"] == pytest.approx([0, h / math.sqrt(2), h / math.sqrt(2)], abs=1e-9)


def test_begin_end_restores_units_and_data_order(tmp_path):
    text = """1 2 10 0 0
*begin sub
*units tape feet
*data normal from to compass clino tape
1 2 90 0 10
*end sub
2 3 10 0 0
*begin
*units tape yards
*end
3 4 10 0 0
"""
    coords, legs = svx(tmp_path, text, allow_disconnected=True)  # sub.* is intentionally separate
    assert coords["4"] == pytest.approx([0, 30, 0])
    assert ("sub.1", "sub.2", pytest.approx(3.048)) in legs


def test_station_names_follow_survex_default_lowercase(tmp_path):
    coords, _ = svx(tmp_path, "A b 10 0 0\nB c 10 90 0\n")
    assert coords["c"] == pytest.approx([10, 10, 0])


def test_fix_and_leg_names_match_case_insensitively(tmp_path):
    coords, _ = svx(tmp_path, "*fix A 0 0 0\na b 10 0 0\n")
    assert coords["b"] == pytest.approx([0, 10, 0])


def test_disconnected_components_are_rejected(tmp_path):
    with pytest.raises(ValueError, match="not connected"):
        svx(tmp_path, "a b 10 0 0\nx y 10 0 0\n")


@pytest.mark.parametrize("cmd", ["*equate b child.x", "*declination 90 degrees", "*include other",
                                 "*case toupper", "*infer plumbs on", "*calibrate tape 0.1",
                                 "*sd tape 0.1 metres", "*alias station - ..", "*cs UTM30",
                                 "*set blank x09x20", "*EQUATE a b"])
def test_unsupported_commands_raise(tmp_path, cmd):
    with pytest.raises(NotImplementedError, match=rf"t\.svx:2: \*{cmd.split()[0][1:].lower()}"):
        svx(tmp_path, f"1 2 10 0 0\n{cmd}\n")


def test_harmless_commands_are_ignored(tmp_path):
    coords, _ = svx(tmp_path, "*title x\n*date 2026.09.18\n*team Ian notes\n1 2 10 0 0\n")
    assert np.allclose(coords["2"], [0, 10, 0])
