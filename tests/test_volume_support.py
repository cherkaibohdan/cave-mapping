"""Analytic topology checks for reconstructed passage volume.

These fixtures distinguish empty passage from an enclosed rock pillar or the
space between separate passages. They do not establish measured field accuracy.
"""
import numpy as np
import pytest
from scipy import ndimage

from cavemap.centerline import _fill_interior, _segment_in_volume


@pytest.mark.parametrize('small_wall_gap', [False, True])
def test_ring_passage_keeps_central_rock_pillar(small_wall_gap):
    # A corridor wraps around a rock pillar. In plan, filling the outer outline
    # alone would incorrectly classify that pillar as traversable passage.
    passage = np.zeros((41, 41, 15), dtype=bool)
    passage[5:36, 5:36, 3:12] = True
    passage[13:28, 13:28, :] = False
    wall = passage & ~ndimage.binary_erosion(passage, iterations=3)
    if small_wall_gap:
        # A short sampling hole through the inner wall can be closed by the
        # volume reconstruction. A slice-fill proposal that reopened these
        # inferred wall cells flooded all 2,025 central pillar voxels instead.
        wall[10:13, 20, 7] = False

    reconstructed = _fill_interior(wall)

    # Both sides contain real corridor, but no straight connection may pass
    # through the intervening pillar. Stay away from one-voxel corner rounding.
    assert reconstructed[8, 20, 7]
    assert reconstructed[32, 20, 7]
    assert not reconstructed[14:27, 14:27, 4:11].any()
    assert not _segment_in_volume(
        np.array([8.5, 20.5, 7.5]), np.array([32.5, 20.5, 7.5]),
        reconstructed, np.zeros(3), 1.,
    )


@pytest.mark.parametrize('separation_axis', [1, 2])
def test_parallel_and_stacked_passages_remain_disconnected(separation_axis):
    passage = np.zeros((35, 35, 35), dtype=bool)
    first = [slice(3, 32), slice(5, 14), slice(5, 14)]
    second = list(first)
    second[separation_axis] = slice(20, 29)
    passage[tuple(first)] = True
    passage[tuple(second)] = True
    wall = passage & ~ndimage.binary_erosion(passage)

    reconstructed = _fill_interior(wall)

    # The gap is six voxels wide, comfortably larger than one-voxel closing.
    # This covers both side-by-side and vertically overlapping plan footprints.
    gap = [slice(4, 31), slice(6, 13), slice(6, 13)]
    gap[separation_axis] = slice(14, 20)
    assert not reconstructed[tuple(gap)].any()
    _, components = ndimage.label(reconstructed)
    assert components == 2


def test_nearby_closed_passages_do_not_gain_an_inferred_connection():
    # Two fully observed, individually closed passages are separated by two
    # empty voxel layers. Global closing previously added 406 unsupported gap
    # voxels and merged them. Checks against that incorrect volume could not
    # detect the false connection; independently closing the shells must.
    passage = np.zeros((41, 41, 15), dtype=bool)
    passage[5:16, 5:36, 3:12] = True
    passage[18:29, 5:36, 3:12] = True
    wall = passage & ~ndimage.binary_erosion(passage)

    reconstructed = _fill_interior(wall)

    assert not reconstructed[16:18, 20, 7].any()
    _, components = ndimage.label(reconstructed)
    assert components == 2


@pytest.mark.xfail(
    strict=True,
    reason='Known defect: closing adds a shortcut between arms of one connected passage shell.',
)
def test_connected_hairpin_does_not_gain_a_shortcut_across_rock():
    # Joining the two passages at their far end makes one connected observed
    # shell. Preserving only the number of source components cannot prevent a
    # false shortcut between its arms.
    passage = np.zeros((41, 41, 15), dtype=bool)
    passage[5:16, 5:36, 3:12] = True
    passage[18:29, 5:36, 3:12] = True
    passage[5:29, 29:36, 3:12] = True
    wall = passage & ~ndimage.binary_erosion(passage)
    assert ndimage.label(wall)[1] == 1

    reconstructed = _fill_interior(wall)

    assert not reconstructed[16:18, 20, 7].any()
    assert not _segment_in_volume(
        np.array([10.5, 20.5, 7.5]), np.array([23.5, 20.5, 7.5]),
        reconstructed, np.zeros(3), 1.,
    )
