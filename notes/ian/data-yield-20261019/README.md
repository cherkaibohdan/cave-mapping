# Private source-yield pilot

Results and limits: [REPORT.md](REPORT.md). Counts and source-screen outcomes are committed; raw evidence, coordinates and the built review view stay outside Git. Nothing here writes to Terra's database or publishes places.

`terra_ingest.py` is the Claude Code draft with independently reviewed grouping, coordinate validation, redaction propagation and explicit review links. It uses the standard library and accepts JSON files only. Equal names and nearby points flag possible duplicates; they do not prove identity. Different source cave IDs remain distinct. Unknown accuracy remains null. Closed access remains an access field. Record terms and full-document rights are separate.

`build_pilot.py` applies the reviewed first-region source links, preserves the saved original evidence, derives eight approximate NPS map points and builds JSON/CSV/GeoJSON plus the local viewer. It requires the already-saved evidence, prior source index and original park PDF supplied through its four explicit path arguments. PDF processing uses existing `pypdf` and `pypdfium2`; no network, account or app connection is used. The output folder is private staging and must be outside the repository.

Run the 11 offline regression checks with unittest discovery in this folder. They cover invalid coordinates, unknown accuracy, explicit source identity, withheld aliases, access independent of redaction, unlocated records, document rights and supported map derivation. Actual batch verification additionally checked all 21 original GrottoCenter detail responses, 23 current NPS place pages, source coverage and sensitive-position exclusion.

The local viewer makes no external tile requests. Its only map background is the NPS public-domain map; Leaflet and its license are copied from the existing app. Source links are opened only when selected. No private-business entrance instructions, reconstructed redactions, full uncleared documents or summary-transcribed API rows are packaged.
