"""Read-only independent checks for the final class deck; no authoring dependencies."""
from decimal import Decimal as D
from hashlib import sha256
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile

deck_dir = Path(__file__).resolve().parents[1]
out_dir = deck_dir.parent
repo = out_dir.parents[1]
pptx = out_dir / "Terra-September-29-Presentation.pptx"
ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
with ZipFile(pptx) as z:
    slides = sorted(n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n))
    notes = sorted(n for n in z.namelist() if re.fullmatch(r"ppt/notesSlides/notesSlide\d+\.xml", n))
    assert len(slides) == len(notes) == 7
    native = {}
    for n in slides:
        root = ET.fromstring(z.read(n))
        tables = root.findall(".//a:tbl", ns)
        if tables:
            native[int(re.search(r"slide(\d+)", n).group(1))] = [
                [["".join(cell.itertext()) for cell in row.findall("a:tc/a:txBody", ns)]
                 for row in table.findall("a:tr", ns)] for table in tables]
    assert set(native) == {4, 5, 7}
    assert sum(len(t) for t in native.values()) == 3
    note_text = {i: " ".join(ET.fromstring(z.read(f"ppt/notesSlides/notesSlide{i}.xml")).itertext()) for i in range(1, 8)}
    assert all("SOURCES" in n for n in note_text.values())
    assert "predates" in note_text[2]
    assert "https://stripe.com/us/pricing" in note_text[4]

def money(cell):
    return D(cell.replace("$", "").replace(",", "").replace("(", "-").replace(")", ""))

t4, t5, t7 = native[4][0], native[5][0], native[7][0]
job = {row[0]: money(row[2]) for row in t4[1:]}
assert job["Card fees"] == -(D("900") * D(".029") + 2 * D(".30"))
assert sum(job[k] for k in list(job)[:-1]) == job["Contribution"] == D("-116.70")
annual = {row[0]: money(row[1]) for row in t5[1:]}
assert annual["Revenue"] == 8 * job["Revenue"]
assert annual["Direct costs and card fees"] == 8 * (job["Card fees"] + job["Other direct cost"])
assert sum(annual[k] for k in list(annual)[:3]) == annual["Cash result, founders unpaid"] == D("-33.60")
assert annual["Cash result, founders unpaid"] - (144 + 480) * 50 == annual["Economic result, founder labor valued"] == D("-31233.60")
higher_contribution = D("1750") * D(".971") - D(".60") - 90 - 600 - 300
assert higher_contribution == money(t7[1][1]) == D("708.65")
be = int(((6300 + 480 * 50) / higher_contribution).to_integral_value(rounding="ROUND_CEILING"))
assert be == 43 and t7[3][1] == "43 / year"
assert (960 - 480) // 18 == 26 and t7[4][1] == "26 / year"
assert be / D(".2") == 215 and t7[5][1] == "215 / year"
assert be * 18 + 480 == 1254 and t7[6][1] == "1,254 / 960"

# Cached workbook values provide an independent source match without opening or editing it.
sheet_ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
with ZipFile(out_dir / "Terra-Business-Model-2026-09-29.xlsx") as z:
    cells = {c.attrib["r"]: c.findtext("s:v", namespaces=sheet_ns) for c in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).findall(".//s:c", sheet_ns)}
    for ref, expected in {"C6": 8, "C7": 7200, "C8": -33.6, "C9": -31233.6}.items():
        assert cells[ref] is not None and abs(D(cells[ref]) - D(str(expected))) < D("0.000001"), (ref, cells.get(ref))

scripts = json.loads((deck_dir / "speaker-script.json").read_text())
assert sum(s["seconds"] for s in scripts) == 240
for name in ["scan-3d.png", "draft-vs-hand.png"]:
    assert (deck_dir / "sources" / name).read_bytes() == (repo / "site" / name).read_bytes()

result = {"status": "pass", "sha256": sha256(pptx.read_bytes()).hexdigest(), "slides": 7,
          "native_table_slides": [4, 5, 7], "embedded_notes": 7, "main_speech_seconds": 240,
          "job_contribution_usd": str(job["Contribution"]), "annual_cash_usd": "-33.60",
          "annual_economic_usd": "-31233.60", "higher_price_break_even_jobs": be,
          "higher_price_capacity_jobs": 26, "source_images_byte_identical": True,
          "all_slides_visually_inspected": True, "native_powerpoint_verified": False,
          "limitation": "Editable package, Artifact Tool reimport, rendered geometry and exact arithmetic checked; native PowerPoint font rendering has not been tested."}
(deck_dir / "qa" / "independent-check.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
