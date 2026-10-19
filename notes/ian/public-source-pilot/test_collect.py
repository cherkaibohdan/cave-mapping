"""Offline tests for collect.py. A fake transport stands in for HTTP."""
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import collect  # noqa: E402

NPS = "https://www.nps.gov"
PAGE = NPS + "/maca/planyourvisit/directions.htm"
ROBOTS = NPS + "/robots.txt"


class FakeResponse:
    def __init__(self, status=200, headers=None, body=b""):
        self.status = status
        self.headers = {k.lower(): v for k, v in (headers or {}).items()}
        self.body = io.BytesIO(body)
        self.bytes_read = 0

    def read(self, size):
        data = self.body.read(size)
        self.bytes_read += len(data)
        return data

    def close(self):
        pass


def html(text, content_type="text/html; charset=utf-8", headers=None):
    return FakeResponse(200, {"Content-Type": content_type, **(headers or {})}, text.encode())


class FakeClock:
    def __init__(self):
        self.now, self.sleeps = 0.0, []

    def __call__(self):
        return self.now

    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.now += seconds


class FakeTransport:
    """Serves queued responses per URL. Unlisted URLs, including robots.txt, are 404."""

    def __init__(self, routes, clock):
        self.routes = {u: r if isinstance(r, list) else [r] for u, r in routes.items()}
        self.clock, self.calls, self.times = clock, [], []

    def __call__(self, url, headers, timeout):
        self.calls.append(url)
        self.times.append(self.clock.now)
        assert headers["User-Agent"] == collect.USER_AGENT and timeout == collect.TIMEOUT
        queue = self.routes.get(url)
        if not queue:
            return FakeResponse(404)
        response = queue.pop(0) if len(queue) > 1 else queue[0]
        response.body.seek(0)
        return response


def source(sid="s1", url=PAGE, place="p1", kind="visitor_information", **extra):
    return {"id": sid, "place_id": place, "kind": kind, "url": url,
            "publisher": "National Park Service",
            "reuse": {"status": None, "terms_url": None, "note": None},
            "access": {"classification": None, "note": None}, **extra}


PAGE_HTML = """<html><head><title>Directions</title>
<meta name="dcterms.modified" content="2024-05-01"></head>
<body><nav>Menu</nav><main><p>Visitor   center at 37.18, -86.10.</p></main>
<footer>Footer</footer></body></html>"""


class CollectorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.out = Path(self.tmp.name) / "staging"

    def tearDown(self):
        self.tmp.cleanup()

    def run_sources(self, sources, routes, refresh=False):
        clock = FakeClock()
        transport = FakeTransport(routes, clock)
        checkpoint = collect.Collector(self.out, transport=transport, sleep=clock.sleep,
                                       clock=clock, refresh=refresh).run({"sources": sources})
        return checkpoint, transport, clock

    def record(self, sid):
        return json.loads((self.out / "sources" / (sid + ".json")).read_text(encoding="utf-8"))

    def statuses(self, checkpoint):
        return {e["id"]: e["status"] for e in checkpoint["sources"]}

    def test_provenance_and_sha_survive_rerun_and_refresh_is_explicit(self):
        page = html(PAGE_HTML, headers={"Last-Modified": "Wed, 01 May 2024 00:00:00 GMT"})
        checkpoint, _, _ = self.run_sources([source()], {PAGE: page})
        first = self.record("s1")
        digest = hashlib.sha256(PAGE_HTML.encode()).hexdigest()
        self.assertEqual(checkpoint["counts"]["fetched"], 1)
        self.assertEqual(first["sha256"], digest)
        self.assertEqual(first["bytes"], len(PAGE_HTML.encode()))
        self.assertEqual((self.out / first["evidence_path"]).read_bytes(), PAGE_HTML.encode())
        self.assertEqual(first["final_url"], PAGE)
        self.assertEqual(first["http_last_modified"], "Wed, 01 May 2024 00:00:00 GMT")
        self.assertIsNone(first["source_date_declared"])
        self.assertEqual(first["declared_dates"], [{"name": "dcterms.modified", "value": "2024-05-01"}])
        self.assertTrue(first["retrieved_utc"].endswith("+00:00"))
        self.assertEqual(first["title"], "Directions")
        self.assertEqual(first["main_text"], "Visitor center at 37.18, -86.10.")
        self.assertEqual((first["staging_only"], first["publication_approved"]), (True, False))

        checkpoint, transport, _ = self.run_sources([source()], {})
        self.assertEqual(transport.calls, [])
        self.assertEqual(self.statuses(checkpoint), {"s1": "cached"})
        cached = self.record("s1")
        for key in ("sha256", "retrieved_utc", "http_last_modified", "evidence_path", "final_url"):
            self.assertEqual(cached[key], first[key])

        changed = PAGE_HTML.replace("Directions", "Updated directions")
        checkpoint, _, _ = self.run_sources([source()], {PAGE: html(changed)}, refresh=True)
        refreshed = self.record("s1")
        self.assertEqual(self.statuses(checkpoint), {"s1": "fetched"})
        self.assertNotEqual(refreshed["sha256"], digest)
        self.assertEqual(refreshed["previous_snapshots"][0]["sha256"], digest)
        self.assertTrue((self.out / first["evidence_path"]).is_file())

        checkpoint, _, _ = self.run_sources([source()], {PAGE: FakeResponse(500)}, refresh=True)
        self.assertEqual(checkpoint["sources"][0]["reason"], "http_500; previous snapshot kept")
        self.assertEqual(self.record("s1")["sha256"], refreshed["sha256"])
        checkpoint, transport, _ = self.run_sources([source()], {})
        self.assertEqual((self.statuses(checkpoint), transport.calls), ({"s1": "cached"}, []))

    def test_unknown_accuracy_stays_null_and_original_is_preserved(self):
        coordinate = {"original": "37.18, -86.10", "lat": 37.18, "lng": -86.10, "datum": None,
                      "role": "visitor_center", "accuracy_m": None, "method": None,
                      "assertion_text": "visitor CENTER at 37.18,   -86.10"}
        checkpoint, _, _ = self.run_sources([source(coordinate=coordinate)], {PAGE: html(PAGE_HTML)})
        result = self.record("s1")["coordinate"]
        self.assertEqual(result["classification"], "reported_coordinate_unknown_accuracy")
        self.assertIsNone(result["accuracy_m"])
        self.assertIsNone(result["datum"])
        self.assertEqual(result["original"], "37.18, -86.10")
        self.assertEqual(result["geometry"], {"type": "Point", "coordinates": [-86.10, 37.18]})
        self.assertEqual((result["assertion"], result["review_status"]), ("matched", "assertion_matched"))
        self.assertNotIn("radius", json.dumps(result))
        self.assertIn('"accuracy_m": null', (self.out / "sources" / "s1.json").read_text())
        self.assertEqual(checkpoint["counts"]["unknown_coordinate"], 1)

    def test_accuracy_without_method_or_non_positive_is_not_an_estimate(self):
        point = {"original": "1, 2", "lat": 1.0, "lng": 2.0}
        no_method = collect.coordinate_record({**point, "accuracy_m": 10}, "map", None)
        zero = collect.coordinate_record({**point, "accuracy_m": 0, "method": "GPS"}, "map", None)
        self.assertEqual(no_method["classification"], "reported_coordinate_unknown_accuracy")
        self.assertIn("accuracy_without_method", no_method["reasons"])
        self.assertEqual(zero["classification"], "reported_coordinate_unknown_accuracy")
        self.assertEqual(zero["accuracy_m"], 0)
        self.assertIn("unsupported_accuracy_m", zero["reasons"])

    def test_duplicate_url_and_id(self):
        other = NPS + "/maca/other.htm"
        sources = [
            source("a"),
            source("b", PAGE + "?utm_source=newsletter&fbclid=x", place="p2"),
            source("a", other),
            source("c", PAGE + "?page=2"),
        ]
        checkpoint, transport, _ = self.run_sources(
            sources, {PAGE: html(PAGE_HTML), PAGE + "?page=2": html("<p>Page two</p>")})
        self.assertEqual(transport.calls, [ROBOTS, PAGE, PAGE + "?page=2"])
        self.assertEqual([e["status"] for e in checkpoint["sources"]],
                         ["fetched", "duplicate", "duplicate", "fetched"])
        self.assertEqual(checkpoint["sources"][2]["reason"], "duplicate_id")
        self.assertEqual(self.record("b")["duplicate_of"], "a")
        self.assertEqual(self.record("a")["source_url"], PAGE)
        self.assertEqual(checkpoint["counts"]["duplicates"], 2)
        places = json.loads((self.out / "places.json").read_text())
        self.assertEqual((places["p1"]["source_documents"], places["p1"]["duplicates"]), (2, 1))
        self.assertEqual((places["p2"]["source_documents"], places["p2"]["duplicates"]), (0, 1))
        self.assertEqual(collect.canonical_url("HTTPS://WWW.NPS.GOV/a?b=1&utm_medium=x&fbclid=y&c=%20"),
                         "https://www.nps.gov/a?b=1&c=%20")

    def test_unsafe_urls_are_rejected_without_requests(self):
        unsafe = [
            "http://localhost/x", "http://127.0.0.1/x", "https://10.0.0.1/x",
            "https://user:pw@www.nps.gov/x", "https://user@www.nps.gov/x",
            "file:///etc/passwd", "data:text/html,hi", "javascript:alert(1)", "ftp://www.nps.gov/x",
            "https://www.nps.gov/a/../b", "https://www.nps.gov/a/%2e%2e/b", "https://www.nps.gov/a\\b",
            "https://www.nps.gov/page#section", "https://example.com/", "https://www.nps.gov.evil.com/",
            "https://www.nps.gov:8443/x", "https://www.nps.gov/a b",
        ]
        for url in unsafe:
            self.assertIsNotNone(collect.url_problem(url), url)
        self.assertIsNone(collect.url_problem(PAGE + "?q=1"))
        checkpoint, transport, _ = self.run_sources(
            [source(f"u{i}", url) for i, url in enumerate(unsafe)], {})
        self.assertEqual(transport.calls, [])
        self.assertEqual(checkpoint["counts"]["failed"], len(unsafe))
        self.assertEqual(set(self.statuses(checkpoint).values()), {"rejected"})

    def test_redirects_must_stay_on_the_same_host_and_scheme(self):
        routes = {
            NPS + "/r1": FakeResponse(302, {"Location": "https://evil.example/x"}),
            NPS + "/r2": FakeResponse(301, {"Location": "https://home.nps.gov/x"}),
            NPS + "/r3": FakeResponse(302, {"Location": "/moved"}),
            NPS + "/moved": html("<p>Moved page</p>"),
            NPS + "/r4": FakeResponse(302, {"Location": "http://www.nps.gov/x"}),
        }
        checkpoint, transport, _ = self.run_sources(
            [source(name, NPS + "/" + name) for name in ("r1", "r2", "r3", "r4")], routes)
        self.assertEqual(self.statuses(checkpoint),
                         {"r1": "rejected", "r2": "rejected", "r3": "fetched", "r4": "rejected"})
        self.assertEqual(checkpoint["sources"][1]["reason"], "off_host_redirect")
        self.assertEqual(self.record("r3")["final_url"], NPS + "/moved")
        self.assertTrue(all(url.startswith(NPS + "/") for url in transport.calls))

    def test_robots_disallow_and_unavailable_robots_are_not_fetched(self):
        usgs = "https://www.usgs.gov/page"
        routes = {
            ROBOTS: html("User-agent: *\nDisallow: /private/\n", "text/plain"),
            NPS + "/private/page.htm": html("<p>secret</p>"),
            "https://www.usgs.gov/robots.txt": FakeResponse(503),
            usgs: html("<p>should not be fetched</p>"),
        }
        checkpoint, transport, _ = self.run_sources(
            [source("private", NPS + "/private/page.htm"), source("usgs", usgs)], routes)
        self.assertEqual(self.statuses(checkpoint), {"private": "restricted", "usgs": "restricted"})
        self.assertNotIn(NPS + "/private/page.htm", transport.calls)
        self.assertNotIn(usgs, transport.calls)
        self.assertEqual(checkpoint["counts"]["restricted"], 2)

    def test_obscured_and_uncontrolled_historical_points_never_get_geometry(self):
        point = {"original": "37.1 N 86.1 W", "lat": 37.1, "lng": -86.1, "datum": None,
                 "accuracy_m": None, "method": None, "assertion_text": None}
        obscured = collect.coordinate_record(
            {**point, "role": "deliberately_obscured", "method": "survey", "accuracy_m": 5},
            "visitor_information", None)
        self.assertEqual((obscured["classification"], obscured["geometry"]), ("deliberately_obscured", None))
        for coordinate in ({**point, "role": "entrance"},
                           {**point, "role": "entrance", "method": "dot on 1890 map"},
                           {**point, "lat": None, "lng": None}):
            result = collect.coordinate_record(coordinate, "historical_map", "37.1 N 86.1 W")
            self.assertEqual(result["classification"], "unknown")
            self.assertIsNone(result["geometry"])
            self.assertEqual(result["review_status"], "needs_georeferencing")
            self.assertNotIn("radius", json.dumps(result))
        controlled = collect.coordinate_record(
            {**point, "method": "georeferenced to 6 USGS control points", "accuracy_m": 250},
            "historical_map", None)
        self.assertEqual(controlled["classification"], "georeferenced_estimate")
        self.assertEqual(controlled["accuracy_m"], 250)
        self.assertEqual(controlled["review_status"], "needs_review")

    def test_failed_or_unchecked_assertion_stays_unverified(self):
        coordinate = {"original": "37.18, -86.10", "lat": 37.18, "lng": -86.10,
                      "accuracy_m": None, "method": None,
                      "assertion_text": "Entrance at 37.18, -86.10"}
        cases = [
            ("The park is in Kentucky.", "not_found"),
            ("Entrance at 37.18, -86.1", "not_found"),
            (None, "not_checked"),
        ]
        for page_text, expected in cases:
            result = collect.coordinate_record(coordinate, "visitor_information", page_text)
            self.assertEqual(result["assertion"], expected)
            self.assertFalse(result["assertion_verified"])
            self.assertEqual(result["review_status"], "needs_review")
        missing = collect.coordinate_record({**coordinate, "assertion_text": None}, "map", "Entrance")
        self.assertEqual((missing["assertion"], missing["review_status"]), ("not_supplied", "needs_review"))
        # The original string must also appear, not only the assertion sentence.
        mismatch = collect.coordinate_record(
            {**coordinate, "original": "37.1800, -86.1000", "assertion_text": "Entrance"},
            "visitor_information", "Entrance at 37.18, -86.10")
        self.assertEqual(mismatch["assertion"], "not_found")

    def test_binary_download_requires_explicit_permitted_rights(self):
        base = "https://pubs.usgs.gov/of/2004/1352/"
        pdf = b"%PDF-1.4 test map"
        public = {"status": "public_domain", "terms_url": "https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits", "note": None}
        unknown = {"status": None, "terms_url": None, "note": None}
        sources = [
            source("no_flag", base + "a.pdf", kind="map", reuse=public, download=False),
            source("unknown_rights", base + "b.pdf", kind="map", reuse=unknown, download=True),
            source("not_map", base + "c.pdf", reuse=public, download=True),
            source("gpx", base + "d.gpx", kind="map", reuse=public, download=True),
            source("permitted", base + "e.pdf", kind="map", reuse=public, download=True,
                   coordinate={"original": "x", "lat": 1, "lng": 2, "assertion_text": "x"}),
            source("hidden_pdf", base + "report", kind="map", reuse=unknown),
            source("fake_pdf", base + "f.pdf", kind="historical_map", reuse=public, download=True),
        ]
        hidden = FakeResponse(200, {"Content-Type": "application/pdf"}, pdf)
        routes = {
            base + "e.pdf": FakeResponse(200, {"Content-Type": "application/pdf"}, pdf),
            base + "report": hidden,
            base + "f.pdf": FakeResponse(200, {"Content-Type": "application/pdf"}, b"<html>"),
        }
        checkpoint, transport, _ = self.run_sources(sources, routes)
        self.assertEqual(self.statuses(checkpoint), {
            "no_flag": "metadata_only", "unknown_rights": "metadata_only", "not_map": "metadata_only",
            "gpx": "metadata_only", "permitted": "fetched", "hidden_pdf": "metadata_only",
            "fake_pdf": "failed"})
        for name in ("a.pdf", "b.pdf", "c.pdf", "d.gpx"):
            self.assertNotIn(base + name, transport.calls)
        self.assertEqual(hidden.bytes_read, 0)
        retained = self.record("permitted")
        self.assertTrue(retained["asset_retained"])
        self.assertEqual((self.out / retained["evidence_path"]).read_bytes(), pdf)
        self.assertEqual(retained["coordinate"]["assertion"], "not_checked")
        self.assertIsNone(self.record("hidden_pdf")["sha256"])
        self.assertEqual(checkpoint["counts"]["assets_retained"], 1)
        self.assertEqual(len([p for p in (self.out / "evidence").rglob("*") if p.is_file()]), 1)

    def test_candidates_are_listed_not_fetched_or_accepted(self):
        page = """<main><p>Maps</p>
        <a href="/maca/park-map.pdf#page=2">Park map (PDF)</a>
        <a href="https://www.nps.gov/maca/trail.gpx">Trail</a>
        <a href="/maca/park-map.pdf">Same map</a>
        <a href="https://example.com/other.pdf">Off host</a>
        <a href="/maca/photo.jpg">Photo</a>
        <img src="/maca/tile.png"><script src="/maca/app.js">var x = 1;</script></main>"""
        _, transport, _ = self.run_sources([source()], {PAGE: html(page)})
        candidates = self.record("s1")["candidates"]
        self.assertEqual([c["url"] for c in candidates],
                         [NPS + "/maca/park-map.pdf", NPS + "/maca/trail.gpx"])
        self.assertTrue(all(c["status"] == "candidate" and c["accepted"] is False
                            and c["reuse_status"] is None for c in candidates))
        self.assertEqual(transport.calls, [ROBOTS, PAGE])
        self.assertNotIn("var x", self.record("s1")["main_text"])

    def test_serial_rate_limit_and_short_retry(self):
        slow = NPS + "/slow.htm"
        routes = {
            PAGE: [FakeResponse(429, {"Retry-After": "1"}), html(PAGE_HTML)],
            NPS + "/second.htm": html("<p>Second</p>"),
            slow: FakeResponse(503, {"Retry-After": "3600"}),
        }
        checkpoint, transport, clock = self.run_sources(
            [source("one"), source("two", NPS + "/second.htm"), source("slow", slow)], routes)
        self.assertEqual(self.statuses(checkpoint), {"one": "fetched", "two": "fetched", "slow": "failed"})
        self.assertEqual(transport.calls.count(PAGE), 2)
        self.assertEqual(transport.calls.count(slow), 1)
        self.assertIn(1, clock.sleeps)
        gaps = [b - a for a, b in zip(transport.times, transport.times[1:])]
        self.assertTrue(all(gap >= collect.MIN_INTERVAL - 1e-9 for gap in gaps), gaps)

    def test_size_limits_and_source_cap(self):
        big = FakeResponse(200, {"Content-Type": "text/html",
                                 "Content-Length": str(collect.MAX_BYTES + 1)}, b"x")
        checkpoint, _, _ = self.run_sources([source()], {PAGE: big})
        self.assertEqual(checkpoint["sources"][0]["reason"], "too_large")
        with self.assertRaises(collect.FetchError):
            collect.read_limited(FakeResponse(200, {}, b"x" * 11), limit=10)
        with self.assertRaises(collect.ManifestError):
            self.run_sources([source(f"s{i}") for i in range(collect.MAX_SOURCES + 1)], {})
        manifest = Path(self.tmp.name) / "too-many.json"
        manifest.write_text(json.dumps({"sources": [source(f"s{i}") for i in range(101)]}))
        self.assertEqual(collect.main(["--manifest", str(manifest), "--output", str(self.out)]), 2)


if __name__ == "__main__":
    unittest.main()
