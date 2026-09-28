# 2026-09-28 Public scan smoke test (Claude)

Bohdan asked for a test on public 3D scans with 2D maps. Paired public scan + independent map data is scarce.

## Runs (scripts/run_symbols.py, main at 7469088)
| Scan | Source | Result |
|------|--------|--------|
| Mescla Cave passage, iPhone 13 Pro LAS, 111k pts, extent 2.3 x 3.6 x 5.1 m | https://zenodo.org/records/15077190 (CC BY 4.0) | Plausible passage outline, 1 floor step, 0.3 m2 rubble, steep-section warning. 0.3 s |
| Indian Cave (Utah), Polycam iPhone 12 Pro GLB, 18k pts, extent 3.6 x 4.4 x 3.5 m | https://zenodo.org/records/10286743 (CC BY 4.0, Objaverse/Sketchfab mirror) | Room outline with 3 breakdown blocks and 3.4 m2 of rubble candidates. The mesh is fine (297k faces, 1.8 cm median edge), so the candidates may be real; no map to check. Scale unverified. 1.6 s |

Neither has a reference map, so this is a robustness check only, not accuracy evidence.
Inputs in data/public/{mescla,indian-cave}, outputs in data/processed/public-* (both ignored).

## Findings
- Correction (same day): I first called the Indian Cave rubble false positives from a coarse mesh. Measured mesh resolution is 1.8 cm, as fine as Ian's scans, so that explanation was wrong. Symbol accuracy needs checking against Ian's hand-drawn breakdown symbols, not guessed from an unmapped cave.
- KarstConduitCatalogue (DOI 10.60544/sbjr-z851) usage-license page states open download, CC BY-SA 4.0 (not CC BY as research/03 says). Download goes through a SwissUBase download contract, which appears to need a free account. Still a Bohdan task.
- Talus Cave (Caveatron, 26 stations) on Sketchfab needs a login; survey file may not be attached.

## Next
Run Ian's five caves (origin/ian-initial-work) against their hand-drawn maps; that is Bohdan's CES goal 1 for 2026-10-02.
