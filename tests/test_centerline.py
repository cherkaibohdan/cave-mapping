"""Centerline reliability checks with bounded, analytic geometric inputs."""
import numpy as np
import pytest

from cavemap import centerline


@pytest.mark.parametrize('points', [[], [[0, 0]], [[0, np.nan, 0]], [[0, 0, np.inf]],
                                    [[1j, 0, 0]], [['x', 0, 0]]])
def test_invalid_clouds_rejected(points):
    with pytest.raises(ValueError, match='finite'):
        centerline.extract_centerline(points)


@pytest.mark.parametrize('kwargs', [dict(voxel=0), dict(voxel=np.nan), dict(voxel=True),
    dict(station_spacing=0), dict(station_spacing=np.inf), dict(n_paths=0), dict(n_paths=1.5),
    dict(n_paths=True), dict(smooth=-1), dict(min_branch_m=-1), dict(recenter_radius=0),
    dict(max_grid_cells=0), dict(max_skeleton_nodes=0)])
def test_invalid_options_rejected_before_allocation(kwargs):
    with pytest.raises(ValueError):
        centerline.extract_centerline([[0, 0, 0], [1, 1, 1]], **kwargs)


@pytest.mark.parametrize('points,voxel', [([[0, 0, 0], [1000, 1000, 1000]], .01),
    ([[0, 0, 0], [10, 10, 10]], .01),
    ([[-1e308, 0, 0], [1e308, 0, 0]], 1.),
    ([[0, 0, 0], [1, 1, 1]], 1e-300)])
def test_grid_budget_rejects_before_dense_allocation(points, voxel, monkeypatch):
    def no_allocation(*args, **kwargs):
        pytest.fail('oversized input reached a dense allocation')
    monkeypatch.setattr(centerline.np, 'zeros', no_allocation)
    with pytest.raises(ValueError, match='budget|range|cells'):
        centerline._voxelize(points, voxel, max_grid_cells=100_000)


def test_voxelization_retains_all_points_with_padding():
    points = np.array([[1000.1, -20.2, 3.1], [1001.3, -19.2, 4.1]])
    grid, origin = centerline._voxelize(points, .2)
    indices = np.floor((points - origin) / .2).astype(int)
    assert grid[tuple(indices.T)].all()
    assert grid.sum() == 2
    assert (indices.min(0) >= 2).all()


def test_gaussian_keeps_nonintegral_terminal_endpoint():
    path = np.column_stack((np.linspace(0, 10.75, 20), np.zeros((20, 2))))
    result = centerline._gaussian_smooth_path(path, sigma_m=2., step=1.)
    np.testing.assert_array_equal(result[0], path[0])
    np.testing.assert_array_equal(result[-1], path[-1])


def test_smoothed_spline_preserves_endpoints():
    path = np.array([[0., 0, 0], [1, 4, 0], [2, -2, 0], [3, 3, 0], [4, 0, 0]])
    result = centerline._smooth_resample(path, spacing=.5, smooth=5.)
    np.testing.assert_array_equal(result[[0, -1]], path[[0, -1]])


def test_short_paths_are_resampled_and_duplicates_do_not_break_spline():
    result = centerline._smooth_resample([[0, 0, 0], [0, 0, 0], [10, 0, 0]], 2., .1)
    np.testing.assert_allclose(result[:, 0], np.arange(0, 11, 2))
    collapsed = centerline._smooth_resample(np.ones((6, 3)), 2., .1)
    np.testing.assert_array_equal(collapsed, [[1, 1, 1]])


def test_tiny_station_spacing_rejected_before_resampling():
    with pytest.raises(ValueError, match='stations'):
        centerline._smooth_resample([[0, 0, 0], [10, 0, 0]], 1e-20, 0.)


def test_extension_cannot_jump_to_a_nearby_disconnected_passage():
    # Only the unrelated passage has wall samples beyond the endpoint. Former
    # endpoint extension followed these within its fixed 15 m search radius.
    x, angle = np.meshgrid(np.arange(3.5, 15.6, .2), np.linspace(0, 2*np.pi, 30))
    points = np.column_stack((x.ravel(), 4 + np.cos(angle).ravel(), 3 + np.sin(angle).ravel()))
    path = np.array([[3.5, 2.5, 3.5], [4.5, 2.5, 3.5]])
    volume = np.zeros((20, 10, 10), bool)
    volume[1:6, 1:4, 1:6] = True
    volume[7:17, 3:6, 1:6] = True
    result = centerline._extend_ends(path, points, step=.5, volume=volume,
                                      origin=np.zeros(3), voxel=1.)
    assert result[:, 0].max() < 6
    for a, b in zip(result, result[1:]):
        assert centerline._segment_in_volume(a, b, volume, np.zeros(3), 1.)


def test_volume_guard_detects_short_diagonal_crossing_of_unknown_cell():
    volume = np.ones((4, 4, 4), bool)
    volume[1, 0, 1] = False
    # At x=1 the line is still below y=1, briefly traversing the missing cell.
    assert not centerline._segment_in_volume(np.array([.5, .49, 1.5]),
        np.array([2.5, 2.49, 1.5]), volume, np.zeros(3), 1.)


def test_skeleton_budget_rejected_before_graph_allocation(monkeypatch):
    monkeypatch.setattr(centerline, '_fill_interior', lambda grid: np.ones((3, 3, 3), bool))
    monkeypatch.setattr(centerline, 'skeletonize', lambda grid: grid)
    def no_graph(*args):
        pytest.fail('oversized skeleton reached graph allocation')
    monkeypatch.setattr(centerline, '_skeleton_graph', no_graph)
    with pytest.raises(ValueError, match='skeleton exceeds'):
        centerline.extract_centerline([[0, 0, 0], [1, 1, 1]], max_skeleton_nodes=5)


def test_volume_limited_extension_reports_omitted_end_evidence():
    x, angle = np.meshgrid(np.arange(3.5, 15.6, .2), np.linspace(0, 2*np.pi, 30))
    points = np.column_stack((x.ravel(), 4 + np.cos(angle).ravel(), 3 + np.sin(angle).ravel()))
    volume = np.zeros((20, 10, 10), bool)
    volume[1:6, 1:4, 1:6] = True
    diagnostics = {'endpoint_extensions_limited_by_volume': 0}
    centerline._extend_ends(np.array([[3.5, 2.5, 3.5], [4.5, 2.5, 3.5]]), points,
        step=.5, volume=volume, origin=np.zeros(3), voxel=1., diagnostics=diagnostics)
    assert diagnostics['endpoint_extensions_limited_by_volume'] > 0


def test_incomplete_centerline_exposes_omitted_component_and_unvalidated_navigation(monkeypatch):
    import networkx as nx
    graph = nx.Graph()
    for node, xyz in enumerate([[1.5, 1.5, 1.5], [5.5, 1.5, 1.5],
                                [1.5, 7.5, 1.5], [5.5, 7.5, 1.5]]):
        graph.add_node(node, xyz=np.array(xyz))
    graph.add_edge(0, 1, weight=4.)
    graph.add_edge(2, 3, weight=4.)
    monkeypatch.setattr(centerline, '_skeleton_graph', lambda *args: graph)
    volume = np.ones((10, 10, 10), bool)
    monkeypatch.setattr(centerline, '_voxelize', lambda *args, **kwargs: (volume, np.zeros(3)))
    monkeypatch.setattr(centerline, '_fill_interior', lambda grid: grid)
    result = centerline.extract_centerline([[1.5, 1.5, 1.5], [5.5, 1.5, 1.5]],
        min_branch_m=0, station_spacing=1., n_paths=1)
    assert result.diagnostics['skeleton_components'] == 2
    assert result.diagnostics['unrepresented_skeleton_edges'] == 1
    assert not result.diagnostics['navigation_validated']
    assert any('absent' in message for message in result.warnings)
