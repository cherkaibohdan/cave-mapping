#!/usr/bin/env python3
"""Offline staging collector for a curated manifest of public source pages.

Fetches only the explicit manifest URLs on a fixed allowlist of government
hosts, serially and slowly, honouring robots.txt. Output is internal review
evidence: every record is staging-only and unapproved. Nothing is imported
into, or published by, the Terra app.

    python collect.py --manifest sources.json --output STAGING [--refresh]
"""
import argparse
import hashlib
import http.client
import ipaddress
import json
import os
import re
import socket
import ssl
import sys
import time
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urldefrag, urljoin, urlsplit, urlunsplit
from urllib.robotparser import RobotFileParser

ALLOWED_HOSTS = frozenset({
    "www.nps.gov", "home.nps.gov", "npgallery.nps.gov",
    "www.usgs.gov", "pubs.usgs.gov", "www.dcr.virginia.gov",
})
KINDS = frozenset({"visitor_information", "map", "reuse_terms", "historical_map"})
MAP_KINDS = frozenset({"map", "historical_map"})
# Reuse statuses that permit retaining a binary map. Anything else, including
# null/"unknown", keeps the source as links and metadata only.
PERMITTED_REUSE = frozenset({"public_domain", "permitted"})
MAX_SOURCES = 100
MAX_BYTES = 20 * 1024 * 1024
TIMEOUT = 20
MIN_INTERVAL = 0.7
MAX_RETRIES = 2
MAX_RETRY_AFTER = 30
MAX_REDIRECTS = 5
MAX_ROBOTS_BYTES = 512 * 1024
MAX_TEXT = 200_000
MAX_CANDIDATES = 200
USER_AGENT = "TerraSourcePilot/0.1 (curated low-rate source review)"
DEFAULT_PORT = {"http": 80, "https": 443}
REDIRECTS = {301, 302, 303, 307, 308}
TEXT_TYPES = frozenset({"text/html", "application/xhtml+xml", "text/plain"})
# URLs with these suffixes are binary assets: never requested unless permitted.
BINARY_SUFFIXES = frozenset({
    ".pdf", ".gpx", ".kml", ".kmz", ".geojson", ".json", ".zip", ".tif", ".tiff",
    ".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".js", ".mp4", ".mp3",
})
CANDIDATE_SUFFIXES = (".pdf", ".gpx", ".kml", ".geojson")
TRACKING_KEYS = frozenset({"gclid", "dclid", "fbclid", "msclkid", "mc_cid", "mc_eid", "_ga", "_gl"})
DATE_META = frozenset({
    "article:published_time", "article:modified_time", "date", "dc.date",
    "dc.date.issued", "dc.date.modified", "dcterms.created", "dcterms.issued",
    "dcterms.modified", "last-modified",
})
ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}")
SUCCESS = frozenset({"fetched", "cached"})
COORDINATE_FIELDS = ("original", "lat", "lng", "datum", "role", "accuracy_m", "method", "assertion_text")


class ManifestError(ValueError):
    pass


class FetchError(Exception):
    def __init__(self, status, reason):
        super().__init__(reason)
        self.status, self.reason = status, reason


class UnsafeAddress(OSError):
    pass


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def normalize_text(value):
    return " ".join(str(value).casefold().split())


def url_problem(url):
    """Return why a URL may not be requested, or None if it may."""
    if not isinstance(url, str) or not url or len(url) > 2048:
        return "invalid_url"
    if any(c.isspace() or ord(c) < 32 for c in url) or "\\" in url:
        return "invalid_characters"
    try:
        parts = urlsplit(url)
        port = parts.port
    except ValueError:
        return "invalid_url"
    if parts.scheme not in DEFAULT_PORT:
        return "scheme_not_allowed"
    if "#" in url:
        return "fragment_not_allowed"
    if "@" in parts.netloc:
        return "credentials_not_allowed"
    if (parts.hostname or "") not in ALLOWED_HOSTS:
        return "host_not_allowed"
    if port is not None and port != DEFAULT_PORT[parts.scheme]:
        return "port_not_allowed"
    path = unquote(parts.path)
    if "\\" in path or any(segment in (".", "..") for segment in path.split("/")):
        return "path_traversal"
    return None


def canonical_url(url):
    """Lowercase scheme/host, drop default port and known tracking keys only."""
    parts = urlsplit(url)
    kept = [pair for pair in parts.query.split("&") if pair and not _tracking(pair)]
    return urlunsplit((parts.scheme, parts.hostname, parts.path or "/", "&".join(kept), ""))


def _tracking(pair):
    key = unquote(pair.split("=", 1)[0]).lower()
    return key.startswith("utm_") or key in TRACKING_KEYS


def url_suffix(url):
    return os.path.splitext(unquote(urlsplit(url).path))[1].lower()


def media_type(header):
    return (header or "").split(";", 1)[0].strip().lower()


def charset(header):
    match = re.search(r"charset=[\"']?([A-Za-z0-9._-]+)", header or "", re.I)
    return match.group(1) if match else "utf-8"


# --- Network ---------------------------------------------------------------

class Response:
    def __init__(self, status, headers, raw, connection):
        self.status, self.headers = status, headers
        self._raw, self._connection = raw, connection

    def read(self, size):
        return self._raw.read(size)

    def close(self):
        self._connection.close()


def _require_public_address(host, port):
    for info in socket.getaddrinfo(host, port, type=socket.SOCK_STREAM):
        if not ipaddress.ip_address(info[4][0].split("%")[0]).is_global:
            raise UnsafeAddress(host)


def http_transport(url, headers, timeout):
    """One GET without automatic redirects or decompression."""
    parts = urlsplit(url)
    port = parts.port or DEFAULT_PORT[parts.scheme]
    _require_public_address(parts.hostname, port)
    if parts.scheme == "https":
        connection = http.client.HTTPSConnection(
            parts.hostname, port, timeout=timeout, context=ssl.create_default_context())
    else:
        connection = http.client.HTTPConnection(parts.hostname, port, timeout=timeout)
    target = (parts.path or "/") + ("?" + parts.query if parts.query else "")
    try:
        connection.request("GET", target, headers=headers)
        raw = connection.getresponse()
    except BaseException:
        connection.close()
        raise
    return Response(raw.status, {k.lower(): v for k, v in raw.getheaders()}, raw, connection)


def read_limited(response, limit=MAX_BYTES):
    declared = response.headers.get("content-length", "")
    if declared.isdigit() and int(declared) > limit:
        raise FetchError("failed", "too_large")
    chunks, total = [], 0
    while True:
        chunk = response.read(65536)
        if not chunk:
            return b"".join(chunks)
        total += len(chunk)
        if total > limit:
            raise FetchError("failed", "too_large")
        chunks.append(chunk)


class Fetcher:
    """Serial, paced GETs with robots.txt checks and same-host redirects."""

    def __init__(self, transport, sleep, clock):
        self.transport, self.sleep, self.clock = transport, sleep, clock
        self.last = None
        self.robots = {}
        self.delay = {}

    def _pace(self, origin):
        interval = max(MIN_INTERVAL, self.delay.get(origin, 0))
        if self.last is not None:
            wait = interval - (self.clock() - self.last)
            if wait > 0:
                self.sleep(wait)
        self.last = self.clock()

    def _request(self, url):
        origin = _origin(url)
        for attempt in range(MAX_RETRIES + 1):
            self._pace(origin)
            try:
                response = self.transport(url, {
                    "User-Agent": USER_AGENT, "Accept-Encoding": "identity",
                }, TIMEOUT)
            except UnsafeAddress:
                raise FetchError("rejected", "private_address")
            except (OSError, http.client.HTTPException, ValueError) as e:
                raise FetchError("failed", "network_error: " + type(e).__name__)
            if response.status in (429, 503) and attempt < MAX_RETRIES:
                wait = _retry_after(response.headers.get("retry-after"), attempt)
                response.close()
                if wait is None:
                    raise FetchError("failed", f"http_{response.status}_retry_after_too_long")
                self.sleep(wait)
                continue
            return response

    def get(self, url, check_robots=True):
        """Return (response, final_url); the body is unread."""
        current = url
        for _ in range(MAX_REDIRECTS + 1):
            if check_robots and not self.allowed(current):
                raise FetchError("restricted", "robots_disallowed")
            response = self._request(current)
            if response.status not in REDIRECTS:
                return response, current
            location = response.headers.get("location")
            response.close()
            if not location:
                raise FetchError("failed", "redirect_without_location")
            target = urljoin(current, location)
            problem = url_problem(target)
            if problem:
                raise FetchError("rejected", "redirect_" + problem)
            if urlsplit(target).hostname != urlsplit(url).hostname:
                raise FetchError("rejected", "off_host_redirect")
            if urlsplit(current).scheme == "https" and urlsplit(target).scheme != "https":
                raise FetchError("rejected", "redirect_downgrade")
            current = target
        raise FetchError("failed", "too_many_redirects")

    def allowed(self, url):
        origin = _origin(url)
        if origin not in self.robots:
            self.robots[origin] = self._load_robots(origin)
        parser = self.robots[origin]
        return parser is not None and parser.can_fetch(USER_AGENT, url)

    def _load_robots(self, origin):
        # 404/410: no robots file, everything allowed. Any other failure,
        # including 401/403/5xx, is treated as a complete disallow.
        try:
            response, _ = self.get(origin + "/robots.txt", check_robots=False)
        except FetchError:
            return None
        try:
            if response.status in (404, 410):
                lines = []
            elif response.status == 200:
                lines = read_limited(response, MAX_ROBOTS_BYTES).decode("utf-8", "replace").splitlines()
            else:
                return None
        except FetchError:
            return None
        finally:
            response.close()
        parser = RobotFileParser()
        parser.parse(lines)
        delay = parser.crawl_delay(USER_AGENT)
        if delay:
            self.delay[origin] = float(delay)
        return parser


def _origin(url):
    parts = urlsplit(url)
    return f"{parts.scheme}://{parts.hostname}"


def _retry_after(value, attempt):
    if value and value.strip().isdigit():
        seconds = int(value.strip())
        return seconds if seconds <= MAX_RETRY_AFTER else None
    return 2.0 * (attempt + 1)


# --- Content analysis ------------------------------------------------------

class PageParser(HTMLParser):
    """Visible text, <main> text, links, title and declared date metadata."""
    SKIP = frozenset({"script", "style", "noscript", "template", "svg"})
    BOILERPLATE = frozenset({"nav", "header", "footer", "aside", "form"})

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = {"skip": 0, "boilerplate": 0, "main": 0, "title": 0}
        self.saw_main = False
        self.text, self.main, self.body, self.title = [], [], [], []
        self.links, self.dates = [], []
        self.anchor = None

    def _kind(self, tag):
        if tag in self.SKIP:
            return "skip"
        if tag in self.BOILERPLATE:
            return "boilerplate"
        return tag if tag in ("main", "title") else None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        kind = self._kind(tag)
        if kind:
            self.depth[kind] += 1
            self.saw_main |= kind == "main"
        if tag == "meta":
            name = (attrs.get("name") or attrs.get("property") or "").lower()
            if name in DATE_META and attrs.get("content"):
                self.dates.append({"name": name, "value": attrs["content"].strip()})
        elif tag == "a" and attrs.get("href"):
            self.anchor = {"href": attrs["href"], "text": []}

    def handle_endtag(self, tag):
        kind = self._kind(tag)
        if kind and self.depth[kind]:
            self.depth[kind] -= 1
        if tag == "a" and self.anchor:
            self.links.append(self.anchor)
            self.anchor = None

    def handle_data(self, data):
        if self.depth["skip"]:
            return
        if self.depth["title"]:
            self.title.append(data)
            return
        self.text.append(data)
        if self.depth["main"]:
            self.main.append(data)
        elif not self.depth["boilerplate"]:
            self.body.append(data)
        if self.anchor is not None:
            self.anchor["text"].append(data)


def analyse(body, content_type, final_url):
    """Extract reviewable text and candidate links. Returns (fields, page_text)."""
    try:
        text = body.decode(charset(content_type), "replace")
    except LookupError:
        text = body.decode("utf-8", "replace")
    if media_type(content_type) == "text/plain":
        return {"title": None, "main_text": " ".join(text.split())[:MAX_TEXT],
                "declared_dates": [], "candidates": []}, text
    parser = PageParser()
    parser.feed(text)
    parser.close()
    main = parser.main if parser.saw_main else parser.body
    fields = {
        "title": " ".join("".join(parser.title).split()) or None,
        "main_text": " ".join(" ".join(main).split())[:MAX_TEXT],
        "declared_dates": parser.dates,
        "candidates": candidate_links(parser.links, final_url),
    }
    return fields, " ".join(parser.text)


def candidate_links(links, base_url):
    """On-host PDF/GPX/KML/GeoJSON links, listed for review and never fetched."""
    host, found, seen = urlsplit(base_url).hostname, [], set()
    for link in links:
        target = urldefrag(urljoin(base_url, link["href"].strip()))[0]
        if url_problem(target) or urlsplit(target).hostname != host:
            continue
        suffix = url_suffix(target)
        if suffix not in CANDIDATE_SUFFIXES or canonical_url(target) in seen:
            continue
        seen.add(canonical_url(target))
        found.append({
            "url": target, "text": " ".join("".join(link["text"]).split()) or None,
            "type": suffix[1:], "status": "candidate", "reuse_status": None, "accepted": False,
        })
        if len(found) >= MAX_CANDIDATES:
            break
    return found


# --- Coordinates -----------------------------------------------------------

def _number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value == value \
        and abs(value) != float("inf")


def coordinate_record(coordinate, kind, page_text):
    """Classify a manifest coordinate without inferring precision or radius."""
    if coordinate is None:
        return None
    result = {key: coordinate.get(key) for key in COORDINATE_FIELDS}
    reasons = []
    lat, lng = coordinate.get("lat"), coordinate.get("lng")
    has_point = _number(lat) and _number(lng) and -90 <= lat <= 90 and -180 <= lng <= 180
    if not has_point and (lat is not None or lng is not None):
        reasons.append("invalid_lat_lng")
    accuracy = coordinate.get("accuracy_m")
    supported_accuracy = _number(accuracy) and accuracy > 0
    if accuracy is not None and not supported_accuracy:
        reasons.append("unsupported_accuracy_m")
    method = coordinate.get("method")
    has_method = isinstance(method, str) and bool(method.strip())
    obscured = "deliberately_obscured" in (coordinate.get("role"), method)
    georeferencing_needed = False

    if obscured:
        classification = "deliberately_obscured"
    elif has_point and has_method and supported_accuracy:
        classification = "georeferenced_estimate"
    elif kind == "historical_map":
        classification, georeferencing_needed = "unknown", True
    elif has_point:
        classification = "reported_coordinate_unknown_accuracy"
        if supported_accuracy:
            reasons.append("accuracy_without_method")
    else:
        classification = "unknown"
    result["classification"] = classification
    result["geometry"] = (
        {"type": "Point", "coordinates": [lng, lat]}
        if has_point and classification in ("georeferenced_estimate", "reported_coordinate_unknown_accuracy")
        else None)

    assertion = coordinate.get("assertion_text")
    if page_text is None:
        result["assertion"] = "not_checked"
    elif not isinstance(assertion, str) or not assertion.strip():
        result["assertion"] = "not_supplied"
    else:
        page = normalize_text(page_text)
        original = coordinate.get("original")
        matched = normalize_text(assertion) in page and (
            not isinstance(original, str) or normalize_text(original) in page)
        result["assertion"] = "matched" if matched else "not_found"
    result["assertion_verified"] = result["assertion"] == "matched"
    result["review_status"] = (
        "needs_georeferencing" if georeferencing_needed
        else "assertion_matched" if result["assertion_verified"] else "needs_review")
    result["reasons"] = reasons
    return result


# --- Collection ------------------------------------------------------------

def manifest_sources(manifest):
    if not isinstance(manifest, dict) or not isinstance(manifest.get("sources"), list):
        raise ManifestError("Manifest must be an object with a sources array")
    if len(manifest["sources"]) > MAX_SOURCES:
        raise ManifestError(f"At most {MAX_SOURCES} sources per invocation")
    return manifest["sources"]


def source_problem(source):
    if not isinstance(source, dict):
        return "source_not_object"
    for key in ("id", "place_id"):
        if not isinstance(source.get(key), str) or not ID_RE.fullmatch(source[key]):
            return "invalid_" + key
    if source.get("kind") not in KINDS:
        return "invalid_kind"
    if not isinstance(source.get("url"), str):
        return "invalid_url"
    for key in ("reuse", "access", "coordinate"):
        if source.get(key) is not None and not isinstance(source[key], dict):
            return "invalid_" + key
    if "download" in source and not isinstance(source["download"], bool):
        return "invalid_download"
    return None


def pdf_permitted(source):
    """Binary retention needs explicit download, a map kind and permitted reuse."""
    return (source.get("download") is True and source["kind"] in MAP_KINDS
            and (source.get("reuse") or {}).get("status") in PERMITTED_REUSE)


def _pick(value, keys):
    value = value or {}
    return {key: value.get(key) for key in keys}


def base_record(source):
    declared = source.get("source_date")
    return {
        "id": source["id"], "place_id": source["place_id"], "kind": source["kind"],
        "publisher": source.get("publisher"), "source_url": source["url"],
        "canonical_url": None, "final_url": None, "status": None, "reason": None,
        "duplicate_of": None,
        "retrieved_utc": None, "http_last_modified": None, "content_type": None,
        "sha256": None, "bytes": None, "evidence_path": None,
        # A date the source itself declares; never the retrieval date.
        "source_date_declared": declared if isinstance(declared, str) else None,
        "declared_dates": [], "title": None, "main_text": None, "candidates": [],
        "reuse": _pick(source.get("reuse"), ("status", "terms_url", "note")),
        "access": _pick(source.get("access"), ("classification", "note")),
        "download_requested": source.get("download") is True, "asset_retained": False,
        "coordinate": None, "previous_snapshots": [],
        "staging_only": True, "publication_approved": False, "internal_only": True,
    }


SNAPSHOT_FIELDS = ("final_url", "retrieved_utc", "http_last_modified", "content_type",
                   "sha256", "bytes", "evidence_path", "asset_retained")


class Collector:
    def __init__(self, output, transport=http_transport, sleep=time.sleep,
                 clock=time.monotonic, refresh=False):
        self.output = Path(output)
        self.refresh = refresh
        self.fetcher = Fetcher(transport, sleep, clock)
        for name in ("evidence", "sources"):
            (self.output / name).mkdir(parents=True, exist_ok=True)

    def run(self, manifest):
        sources = manifest_sources(manifest)
        entries, seen_ids, seen_urls = [], set(), {}
        for index, source in enumerate(sources):
            entries.append(self.process(index, source, seen_ids, seen_urls))
            self.write_checkpoint(entries, len(sources), complete=False)
        _write_json(self.output / "places.json", group_places(entries))
        return self.write_checkpoint(entries, len(sources), complete=True)

    def process(self, index, source, seen_ids, seen_urls):
        problem = source_problem(source)
        if problem:
            return {"index": index, "id": source.get("id") if isinstance(source, dict) else None,
                    "status": "invalid", "reason": problem}
        if source["id"] in seen_ids:
            return {"index": index, "id": source["id"], "place_id": source["place_id"],
                    "status": "duplicate", "reason": "duplicate_id"}
        seen_ids.add(source["id"])
        record = base_record(source)
        problem = url_problem(source["url"])
        if problem:
            return self.finish(index, record, source, "rejected", problem, None)
        record["canonical_url"] = canonical_url(source["url"])
        if record["canonical_url"] in seen_urls:
            record["duplicate_of"], page_text = seen_urls[record["canonical_url"]]
            return self.finish(index, record, source, "duplicate", "duplicate_url", page_text)
        status, reason, page_text = self.obtain(source, record)
        seen_urls[record["canonical_url"]] = (source["id"], page_text)
        return self.finish(index, record, source, status, reason, page_text)

    def obtain(self, source, record):
        previous = self.load_record(source["id"])
        if previous and not self.refresh and self.reusable(previous, source, record):
            for key in SNAPSHOT_FIELDS:
                record[key] = previous.get(key)
            if record["asset_retained"]:
                return "cached", None, None
            return "cached", None, self.apply_analysis(record, self.evidence(record["sha256"]))
        suffix = url_suffix(source["url"])
        if suffix in BINARY_SUFFIXES and not (suffix == ".pdf" and pdf_permitted(source)):
            return "metadata_only", "binary_rights_not_permitted", None
        try:
            response, final_url = self.fetcher.get(source["url"])
        except FetchError as e:
            return e.status, e.reason, None
        try:
            record["final_url"] = final_url
            if response.status in (401, 403, 451):
                return "restricted", f"http_{response.status}", None
            if response.status != 200:
                return "failed", f"http_{response.status}", None
            record["content_type"] = response.headers.get("content-type")
            record["http_last_modified"] = response.headers.get("last-modified")
            ctype = media_type(record["content_type"])
            is_text = ctype in TEXT_TYPES
            if not is_text and not (pdf_permitted(source) and ctype == "application/pdf"):
                return "metadata_only", "binary_rights_not_permitted", None
            body = read_limited(response)
        except FetchError as e:
            return e.status, e.reason, None
        finally:
            response.close()
        if not is_text and not body.startswith(b"%PDF-"):
            return "failed", "not_a_pdf", None
        record["sha256"] = self.store_evidence(body)
        record["bytes"] = len(body)
        record["evidence_path"] = self.evidence_path(record["sha256"]).relative_to(self.output).as_posix()
        record["retrieved_utc"] = utc_now()
        record["asset_retained"] = not is_text
        return "fetched", None, self.apply_analysis(record, body)

    def apply_analysis(self, record, body):
        if record["asset_retained"]:
            return None
        fields, page_text = analyse(body, record["content_type"], record["final_url"])
        record.update(fields)
        return page_text

    def reusable(self, previous, source, record):
        if previous.get("status") not in SUCCESS or previous.get("canonical_url") != record["canonical_url"]:
            return False
        if previous.get("asset_retained") and not pdf_permitted(source):
            return False
        path = self.evidence_path(previous.get("sha256") or "")
        return path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == previous["sha256"]

    def finish(self, index, record, source, status, reason, page_text):
        record["status"], record["reason"] = status, reason
        record["coordinate"] = coordinate_record(source.get("coordinate"), source["kind"], page_text)
        reason = self.save_record(record)
        entry = {"index": index, "id": record["id"], "place_id": record["place_id"],
                 "status": status, "reason": reason, "sha256": record["sha256"],
                 "duplicate_of": record["duplicate_of"]}
        coordinate = record["coordinate"]
        if coordinate is not None:
            entry["coordinate"] = coordinate["classification"]
            entry["coordinate_review"] = coordinate["review_status"]
            if coordinate["accuracy_m"] is None:
                entry["unknown_accuracy"] = True
        if record["asset_retained"]:
            entry["asset_retained"] = True
        return {k: v for k, v in entry.items() if v is not None}

    def save_record(self, record):
        path = self.output / "sources" / (record["id"] + ".json")
        existing = self.load_record(record["id"])
        if existing and existing.get("status") in SUCCESS:
            if record["status"] in ("failed", "rejected", "restricted"):
                # A failed refresh never discards a previously accepted snapshot.
                return (record["reason"] or record["status"]) + "; previous snapshot kept"
            history = existing.get("previous_snapshots") or []
            if existing.get("sha256") and existing["sha256"] != record["sha256"]:
                history = history + [{k: existing.get(k) for k in ("sha256", "retrieved_utc", "final_url")}]
            record["previous_snapshots"] = history
        _write_json(path, record)
        return record["reason"]

    def load_record(self, source_id):
        path = self.output / "sources" / (source_id + ".json")
        if not path.is_file():
            return None
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            return None

    def evidence_path(self, digest):
        return self.output / "evidence" / "sha256" / digest[:2] / digest

    def evidence(self, digest):
        return self.evidence_path(digest).read_bytes()

    def store_evidence(self, body):
        digest = hashlib.sha256(body).hexdigest()
        path = self.evidence_path(digest)
        if not path.is_file():
            path.parent.mkdir(parents=True, exist_ok=True)
            temporary = path.with_suffix(".tmp")
            temporary.write_bytes(body)
            os.replace(temporary, path)
        return digest

    def write_checkpoint(self, entries, requested, complete):
        statuses = [e["status"] for e in entries]
        checkpoint = {
            "updated_utc": utc_now(), "complete": complete,
            "counts": {
                "requested": requested,
                "fetched": statuses.count("fetched"),
                "cached": statuses.count("cached"),
                "duplicates": statuses.count("duplicate"),
                "failed": sum(s in ("failed", "rejected", "invalid") for s in statuses),
                "restricted": statuses.count("restricted"),
                "metadata_only": statuses.count("metadata_only"),
                "unknown_coordinate": sum(bool(e.get("unknown_accuracy")) for e in entries),
                "assets_retained": sum(bool(e.get("asset_retained")) for e in entries),
            },
            "staging_only": True, "publication_approved": False,
            "sources": entries,
        }
        _write_json(self.output / "checkpoint.json", checkpoint)
        return checkpoint


def group_places(entries):
    places = {}
    for entry in entries:
        if "place_id" not in entry:
            continue
        place = places.setdefault(entry["place_id"], {"source_documents": 0, "duplicates": 0, "sources": []})
        if entry["status"] == "duplicate":
            place["duplicates"] += 1
        else:
            place["source_documents"] += 1
        place["sources"].append({k: entry.get(k) for k in ("id", "status", "duplicate_of") if k in entry})
    return places


def _write_json(path, value):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--refresh", action="store_true", help="refetch sources that already have snapshots")
    args = parser.parse_args(argv)
    try:
        manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
        checkpoint = Collector(args.output, refresh=args.refresh).run(manifest)
    except (ManifestError, ValueError, OSError) as e:
        print("collect.py: " + str(e), file=sys.stderr)
        return 2
    print(json.dumps(checkpoint["counts"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
