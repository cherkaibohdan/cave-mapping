import urllib.error

from cavemap.leads import context
from cavemap.leads.geo import BBox


def test_busy_server_is_retried():
    calls = []

    def flaky(url, bbox, timeout, with_flag=False):
        calls.append(bbox)
        if len(calls) < 3:
            raise urllib.error.URLError("HTTP Error 504: Gateway Time-out")
        return [{"attributes": {"OBJECTID": 1}}], False

    original = context._query
    context._query = flaky
    try:
        out = context._query_all("u", BBox(-86.1, 37.0, -86.0, 37.1), 5, sleep=lambda s: None)
    finally:
        context._query = original
    assert len(calls) == 3 and out == [{"attributes": {"OBJECTID": 1}}]


def test_truncated_answers_split_until_complete():
    # The fake service holds 40 features on a grid and answers at most 15 per request.
    features = [{"attributes": {"OBJECTID": i}, "x": -86.1 + 0.0025 * (i % 40) + 0.001, "y": 37.05} for i in range(40)]

    def capped(url, bbox, timeout, with_flag=False):
        inside = [f for f in features if bbox.west <= f["x"] < bbox.east and bbox.south <= f["y"] < bbox.north]
        return inside[:15], len(inside) > 15

    original = context._query
    context._query = capped
    try:
        out = context._query_all("u", BBox(-86.1, 37.0, -86.0, 37.1), 5, sleep=lambda s: None)
    finally:
        context._query = original
    assert sorted(f["attributes"]["OBJECTID"] for f in out) == list(range(40))


def test_a_hung_service_gives_up_within_the_budget():
    now = [0.0]

    def hangs(url, bbox, timeout, with_flag=False):
        now[0] += timeout  # every request burns its whole timeout
        raise TimeoutError("timed out")

    def sleep(seconds):
        now[0] += seconds

    original = context._query
    context._query = hangs
    try:
        try:
            context._query_all("u", BBox(-86.1, 37.0, -86.0, 37.1), 45, sleep=sleep, clock=lambda: now[0])
        except RuntimeError as exc:
            assert "gave up" in str(exc)
        else:
            raise AssertionError("expected a timeout")
    finally:
        context._query = original
    assert now[0] <= context.LAYER_BUDGET_S + 1


def test_failure_after_all_splits_is_reported():
    def down(url, bbox, timeout, with_flag=False):
        raise urllib.error.URLError("down")

    original = context._query
    context._query = down
    try:
        try:
            context._query_all("u", BBox(-86.1, 37.0, -86.0, 37.1), 5, sleep=lambda s: None)
        except urllib.error.URLError:
            pass
        else:
            raise AssertionError("expected the failure to surface")
    finally:
        context._query = original
