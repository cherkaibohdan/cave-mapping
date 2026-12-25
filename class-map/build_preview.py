"""Build a read-only, portable map preview with no site credentials or private pins."""
from pathlib import Path
from base64 import b64encode
import json
import mimetypes
import re

here = Path(__file__).resolve().parent

def encoded(path):
    return b64encode(path.read_bytes()).decode("ascii")

def asset(path):
    return "data:" + mimetypes.guess_type(path)[0] + ";base64," + encoded(path)

def style(match):
    css_path = here / match[1]
    css = css_path.read_text()
    if css_path.name == "leaflet.css":
        css = re.sub(r'url\((images/[^)]+)\)',lambda m:'url('+asset(css_path.parent / m[1])+')',css)
    return "<style>\n" + css + "\n</style>"

scripts = []
def script(match):
    name = match[2]
    if name == "hosted-workspace.js":
        return ""
    code = (here / name).read_text()
    if name == "static-guest.js":
        code = code.replace("document.currentScript.src", "location.href")
    if name in ("site_photos_data.js","austin_pin_data.js"):
        code = re.sub(r'(?<=")((?:austin|site)_photos/[a-zA-Z0-9_.-]+)(?=")',lambda m:asset(here / m[1]),code)
    if name == "finder.js":
        code = code.replace('img.src = "sections/s"+label(p.i)+(close?"-b.jpg":"-a.jpg");',
                            'img.src = window.terrainImages[label(p.i) + (close?"b":"a")];')
    code = code.replace("</script", r"<\/script")
    scripts.append("<script" + match[1] + ">\n" + code + "\n</script>")
    return ""

page = (here / "index.html").read_text()
page = re.sub(r'<link rel="stylesheet" href="([^"?]+)(?:\?[^"]*)?"\s*/?>', style, page)
page = re.sub(r'<script([^>]*?) src="([^"?]+)(?:\?[^"]*)?"[^>]*></script>',script,page)
assert not re.search(r'<script[^>]+src=',page)
assert not any("hosted-workspace.js" in code for code in scripts)
bins = {p.name: encoded(p) for p in sorted((here/'data').glob('*.bin'))}
images = {p.stem[1:].replace("-",""):asset(p) for p in sorted((here/'sections').glob("*.jpg"))}
assert len(images)==28 and any('window.terrainImages[' in code for code in scripts)
shim = """<script>
(() => {
  const get = window.fetch.bind(window);
  const files = """ + json.dumps(bins, separators=(',', ':')) + """;
  window.terrainImages = """ + json.dumps(images) + """;
  window.fetch = async function(input, options) {
    const url = new URL(input instanceof Request ? input.url : input, location.href);
    if (url.origin === location.origin && url.pathname.includes("/data/")) {
      const name = url.pathname.split("/").pop();
      if (files[name]) return new Response(Uint8Array.from(atob(files[name]), c=>c.charCodeAt(0)));
    }
    return get(input, options);
  };
  window.TerraWorkspace = {
    openFiles: () => window.TerraApp.message("Private files are available on the hosted map."),
    openAccount: () => window.TerraApp.message("Sign in on the hosted map.")
  };
})();
</script>"""
page = page.replace('<body>', '<body data-start-finder>').replace('<title>Terra</title>', '<title>Terra · Lead finder preview</title>')
page = page.replace('</body>',shim + "\n".join(scripts) + '\n</body>')
dest = here / 'Terra.local.html'
dest.write_text(page)
print(dest)
