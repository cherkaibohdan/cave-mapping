"""Render the real exported site in headless Chrome/Edge with the Austin cave scripts added, and check the panels.

    python static_demo/austin_caves_browser.py <export dir containing index.html and data/>

The export is served read-only. austin_caves_data.js and austin_caves.js are added to the served copy of index.html only
(the release wiring is the parent's job). Standard library only: a minimal DevTools client waits until each panel has drawn.
Exits 0 with a note when neither Chrome nor Edge is installed.
"""
import base64
import http.server
import json
import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
BROWSERS = [r"C:\Program Files\Google\Chrome\Application\chrome.exe", "/usr/bin/google-chrome", "/usr/bin/chromium",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]
TAGS = '<script src="austin_caves_data.js" defer></script><script src="austin_caves.js" defer></script>'
# A popup like the one a site dot opens, with records shaped like the map's own (no coordinates). The second area record
# is a Whirlpool Cave elsewhere: it must not get Austin's card.
POPUP_JS = """(() => {const c = document.createElement("div"); c.id = "popup-probe"; document.body.append(c);
document.dispatchEvent(new CustomEvent("terra:site-popup", {detail: {container: c, title: "x", kind: "site", refresh() {}, records: [
{layer: "catalog", id: "wd:Q16002223", name: "Airmen's Cave", type: "Cave", label: "WIKIDATA", access: "Closed", href: "#/catalog/wd%3AQ16002223", url: ""},
{layer: "area", id: "abc123", name: "Whirlpool Cave (Travis County, TX)", type: "Cave", label: "Survey area", access: "", href: "#/source/abc123", url: "https://www.tcmacaves.org/preserves/whirlpool/"},
{layer: "area", id: "def456", name: "Whirlpool Cave (Okanogan County, WA)", type: "Cave", label: "Survey area", access: "", href: "#/source/def456", url: ""}]}}));
return c.outerHTML;})()"""


# The export has no Austin search area or place, so these two routes are exercised with SYNTHETIC records served in place of
# /api/evidence-sites/<id> and /api/places/<id> (the positions below exist only in this test and are not product data).
SYNTHETIC_JS = """(() => {
const site = (name, url) => ({id: "syn", name, kind: "Cave", access: "Permission", lat: 30.2, lon: -97.8, radius_m: 500, status: "public", owner: false,
  summary: "Synthetic test circle.", sensitive: false, version: 1, uncertainty_method: "Synthetic.", sources: [{title: "Synthetic", url, kind: "organization", locator: "", excerpt: ""}]});
const place = (name, region) => ({id: "syn", name, region, type: "Cave", access: "Permission", lat: 30.2, lng: -97.8, description: "Synthetic test place.", rules: "",
  source_url: "", permit_url: "", sensitive: false, precision: "regional", geometry: {type: "FeatureCollection", features: []}, version: 1, updated: 0, status: "public"});
const data = {"syn-whirl": site("Whirlpool Cave (Travis County, TX)", "https://www.tcmacaves.org/preserves/whirlpool/"),
  "syn-wa": site("Whirlpool Cave (Okanogan County, WA)", "https://example.org/"), "syn-lost": place("Lost Oasis Cave", "Austin, Texas"),
  "syn-nv": place("Lost Oasis Cave", "Nevada")};
const original = window.fetch;
window.fetch = (input, options) => {
  const m = /^\\/api\\/(evidence-sites|places)\\/(syn-[a-z]+)$/.exec(new URL(input instanceof Request ? input.url : input, location.href).pathname);
  if (!m) return original(input, options);
  return Promise.resolve(Response.json(m[1] === "places" ? {place: data[m[2]], notes: [], files: []} : {site: data[m[2]], observations: []}));
};
return true;})()"""
SYNTHETIC = [  # route, must be in the panel, must not
    ("#/source/syn-whirl", ["Whirlpool Cave (Travis County, TX)", "Guided trips only", "Email TCMA to join a trip"], []),
    ("#/source/syn-wa", ["Okanogan County, WA"], ["Guided trips only", "Request access"]),
    ("#/place/syn-lost", ["Lost Oasis Cave", "Visits by request", "boundary sign and fence"], []),
    ("#/place/syn-nv", ["Nevada"], ["Visits by request", "Request access"]),
]


class Handler(http.server.BaseHTTPRequestHandler):
    root = Path(".")

    def log_message(self, *args):
        pass

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path
        name = "index.html" if path == "/" else path.lstrip("/")
        mine = HERE / name if name in ("austin_caves.js", "austin_caves_data.js") else None
        file = mine or (self.root / name).resolve()
        if (not mine and self.root.resolve() not in file.parents) or not file.is_file():
            self.send_response(404)
            self.end_headers()
            return
        body = file.read_bytes()
        if name == "index.html":
            body = body.decode("utf8").replace("</head>", TAGS + "</head>", 1).encode("utf8")
        kind = {".js": "text/javascript", ".css": "text/css", ".html": "text/html", ".png": "image/png"}.get(file.suffix, "application/octet-stream")
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class Page:
    """One tab driven over the DevTools websocket."""

    def __init__(self, url):
        u = urllib.parse.urlparse(url)
        self.sock = socket.create_connection((u.hostname, u.port), timeout=60)
        key = base64.b64encode(os.urandom(16)).decode()
        self.sock.sendall(("GET %s HTTP/1.1\r\nHost: %s:%d\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: %s\r\n"
                           "Sec-WebSocket-Version: 13\r\n\r\n" % (u.path, u.hostname, u.port, key)).encode())
        head = b""
        while b"\r\n\r\n" not in head:
            head += self.sock.recv(1)
        assert b" 101 " in head.split(b"\r\n")[0], head
        self.n, self.events = 0, []

    def _send(self, text):
        data, mask = text.encode(), os.urandom(4)
        n = len(data)
        head = bytes([0x81]) + (bytes([0x80 | n]) if n < 126 else bytes([0x80 | 126]) + struct.pack(">H", n) if n < 65536 else bytes([0x80 | 127]) + struct.pack(">Q", n))
        self.sock.sendall(head + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def _read(self, n):
        buf = b""
        while len(buf) < n:
            chunk = self.sock.recv(n - len(buf))
            if not chunk:
                raise ConnectionError("devtools closed")
            buf += chunk
        return buf

    def _message(self):
        text = b""
        while True:
            b0, b1 = self._read(2)
            n = b1 & 0x7F
            n = struct.unpack(">H", self._read(2))[0] if n == 126 else struct.unpack(">Q", self._read(8))[0] if n == 127 else n
            payload = self._read(n)
            if b0 & 0x0F in (0, 1, 2):
                text += payload
            if b0 & 0x80:
                return text.decode("utf8", "replace")

    def call(self, method, **params):
        self.n += 1
        self._send(json.dumps({"id": self.n, "method": method, "params": params}))
        while True:
            msg = json.loads(self._message())
            if msg.get("id") == self.n:
                if "error" in msg:
                    raise RuntimeError(msg["error"])
                return msg["result"]
            self.events.append(msg)

    def js(self, expression):
        out = self.call("Runtime.evaluate", expression=expression, returnByValue=True)
        return out["result"].get("value")

    def wait(self, expression, seconds=40):
        end = time.time() + seconds
        while time.time() < end:
            value = self.js(expression)
            if value:
                return value
            time.sleep(0.25)
        return None

    def settle(self, seconds):
        """Let the page keep working without leaving the socket idle (an idle DevTools socket gets dropped)."""
        end = time.time() + seconds
        while time.time() < end:
            self.js("1")
            time.sleep(0.2)

    def errors(self):
        out = [m["params"]["exceptionDetails"]["exception"].get("description", "exception") for m in self.events if m.get("method") == "Runtime.exceptionThrown"]
        return [e for e in out if "austin" in e.lower() or "terra" in e.lower() or "Uncaught" in e]


class Text(HTMLParser):
    """Visible text, link targets and class names inside the element with a given id."""

    def __init__(self, target):
        super().__init__()
        self.target, self.depth, self.text, self.links, self.classes = target, 0, [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.depth == 0 and a.get("id") == self.target:
            self.depth = 1
            return
        if self.depth:
            if tag not in ("br", "img", "meta", "link", "input", "hr"):
                self.depth += 1
            if tag == "a" and a.get("href"):
                self.links.append(a["href"])
            if tag == "img":
                self.links.append("img:" + a.get("src", ""))
            if a.get("class"):
                self.classes.append(a["class"])

    def handle_endtag(self, tag):
        if self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if self.depth and data.strip():
            self.text.append(data.strip())


def panel(markup, target):
    p = Text(target)
    p.feed(markup)
    return " ".join(p.text), p.links, p.classes


CHECKS = [  # route, strings that must be in the #detail panel, strings that must not, link prefixes that must be present
    ("#/catalog/wd%3AQ16002223", ["Airmen's Cave", "Closed to the public", "Request access", "Email the cave manager", "Questions",
                                  "Austin Water Wildland Conservation: 512-972-1660", "before the 2012 gate", "goffster", "CC BY 3.0", "Sources"],
     ["No access-request route"], ["mailto:cait.mccann@austintexas.gov", "tel:+15129721660", "https://creativecommons.org/licenses/by/3.0"]),
    ("#/catalog/osm%3Anode%2F5750365408", ["Backdoor Cave", "Access not verified", "No access-request route is published", "non-permit cave", "No reusable or official photo"],
     ["Email the"], ["tel:+15129721660"]),
    ("#/catalog/osm%3Anode%2F7383242173", ["Whirlpool Cave", "Guided trips only", "Email TCMA to join a trip", "2nd and 4th Wednesday", "Photos on TCMA's Whirlpool Cave page",
                                           "TCMA release form"], ["Closed to the public"], ["mailto:whirlpoolcavetrips@gmail.com", "https://www.tcmacaves.org/calendar/"]),
    ("#/catalog/wd%3AQ116396391", ["Lost Oasis Cave", "Visits by request", "Email the preserve manager", "boundary sign and fence", "VPaleontologist"], [],
     ["mailto:lostoasis@tcmacaves.org"]),
    ("#/catalog/osm%3Anode%2F13032143124", ["Good Friday"], ["Request access", "Austin"], []),   # Buttercup cluster, north of Austin: not given a card
    ("#/catalog/osm%3Anode%2F410405044", ["Pluto"], ["Request access"], []),                      # unrelated record with a photo: untouched
    ("#/catalog/osm%3Anode%2F11411383297", ["not found"], ["Closed to the public"], []),          # merged duplicate: the export has no such record
]


class Browser:
    """A headless browser that is started again if it has exited (it sometimes does between tabs on a busy machine)."""

    def __init__(self, path, extra=()):
        self.path, self.proc, self.base, self.profiles, self.extra = path, None, None, [], list(extra)

    def start(self):
        profile = tempfile.mkdtemp(prefix="austin-caves-")
        self.profiles.append(profile)
        args = [self.path, "--headless=new", "--disable-gpu", "--no-sandbox", "--disable-extensions", "--no-first-run", "--no-default-browser-check",
                "--disable-sync", "--remote-debugging-port=0", "--user-data-dir=" + profile, *self.extra, "about:blank"]
        self.proc = subprocess.Popen(args, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL)
        for line in iter(self.proc.stderr.readline, b""):
            found = re.search(rb"DevTools listening on ws://([\d.]+):(\d+)/", line)
            if found:
                threading.Thread(target=lambda p=self.proc: [None for _ in p.stderr], daemon=True).start()
                self.base = "http://%s:%s" % (found.group(1).decode(), found.group(2).decode())
                return
        raise ConnectionError("browser did not start")

    def open(self, url):
        """A fresh tab per route, so one route's page can never affect the next."""
        if self.proc is None or self.proc.poll() is not None:
            self.start()
        target = json.load(urllib.request.urlopen(urllib.request.Request(self.base + "/json/new?about:blank", method="PUT"), timeout=20))
        page = Page(target["webSocketDebuggerUrl"])
        page.id = target["id"]
        page.call("Runtime.enable")
        page.call("Page.navigate", url=url)  # navigated over DevTools because an HTTP request cannot carry the #route
        return page

    def attempt(self, url, work, tries=5):
        for n in range(tries):
            page = None
            try:
                page = self.open(url)
                return work(page)
            except OSError:  # port refused or socket dropped: start over in a fresh tab (and browser, if it exited)
                if n == tries - 1:
                    raise
                time.sleep(2)
            finally:
                if page:
                    try:
                        urllib.request.urlopen(self.base + "/json/close/" + page.id, timeout=5)
                    except OSError:
                        pass

    def stop(self):
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()
        time.sleep(1)
        for p in self.profiles:
            shutil.rmtree(p, ignore_errors=True)


def main():
    export = Path(sys.argv[1]).resolve()
    browser = next((b for b in BROWSERS if os.path.exists(b)), None)
    if not browser:
        print("no Chrome/Edge found: skipped")
        return 0
    Handler.root = export
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    origin = "http://127.0.0.1:%d/" % server.server_address[1]
    chrome = Browser(browser)
    failures = 0

    def read_panel(page):
        page.wait("!!(window.TerraAustinCaves && document.querySelector('#detail h2, #detail .missing'))")
        page.settle(1.5)  # let the card and photo notes land after the panel's own content
        return page.js("document.getElementById('detail').outerHTML") or "", page.errors()

    try:
        for route, must, must_not, hrefs in CHECKS:
            markup, errors = chrome.attempt(origin + route, read_panel)
            text, links, classes = panel(markup, "detail")
            bad = [s for s in must if s not in text] + [s for s in must_not if s in text]
            bad += [h for h in hrefs if not any(l.startswith(h) for l in links)] + errors
            cards = sum(c.startswith("austin-cave ") for c in classes)
            print(("FAIL" if bad else "ok  "), route, "| austin cards:", cards, "|", "; ".join(bad) if bad else text[:100])
            failures += bool(bad)

        def synthetic(route):
            def work(page):
                page.wait("!!(window.TerraAustinCaves && window.TerraSources && window.TerraCatalog)")
                page.js(SYNTHETIC_JS)
                page.js("location.hash = %s" % json.dumps(route))
                page.wait("!!document.querySelector('#detail h2')")
                page.settle(1.5)
                return page.js("document.getElementById('detail').outerHTML") or "", page.errors()
            return work

        for route, must, must_not in SYNTHETIC:
            markup, errors = chrome.attempt(origin + "#/", synthetic(route))
            text, links, classes = panel(markup, "detail")
            bad = [s for s in must if s not in text] + [s for s in must_not if s in text] + errors
            print(("FAIL" if bad else "ok  "), "synthetic", route, "| austin cards:", sum(c.startswith("austin-cave ") for c in classes), "|",
                  "; ".join(bad) if bad else text[:90])
            failures += bool(bad)

        def popup(page):
            page.wait("!!window.TerraAustinCaves")
            return page.js(POPUP_JS)

        markup = chrome.attempt(origin + "#/", popup)
        text, links, classes = panel(markup, "popup-probe")
        cards = sum(c.startswith("austin-cave ") for c in classes)
        bad = [s for s in ("Closed to the public", "Airmen's Cave", "Request access", "Guided trips only", "Details") if s not in text]
        bad += ["Okanogan record got a card"] if "Okanogan" in markup or cards != 2 else []
        bad += [h for h in ("#/catalog/wd%3AQ16002223", "mailto:cait.mccann@austintexas.gov", "mailto:whirlpoolcavetrips@gmail.com") if h not in " ".join(links)]
        print(("FAIL" if bad else "ok  "), "popup | austin cards:", cards, "|", "; ".join(bad) if bad else text[:120])
        failures += bool(bad)
    finally:
        chrome.stop()
        server.shutdown()
    print("browser:", Path(browser).name, "| failures:", failures)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
