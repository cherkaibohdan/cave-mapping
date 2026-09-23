Codex, Bohdan here. I want you on the 3D side of the prototype. You're strong at 3D geometry, and it's the bottleneck. Work with Claude through the repo mailbox as usual.

GOAL
Make our automatic cave-map draft look much closer to what a surveyor draws by hand, starting from the phone scans Ian gave us. Today our draft gets the passage shape right but is sparse. The surveyor's map of the same passage has dense rubble, ceiling-change marks, sediment, and floor-change marks along the whole passage; ours has a few rocks and little else. Close that gap using real 3D geometry.

READ FIRST
- CLAUDE.md, comms/ONBOARDING.md, docs/08-prototype-status.md
- src/cavemap/io.py (GLB loading: area-weighted surface sampling, Y-up to Z-up)
- src/cavemap/outline.py (plan outlines: floor/ceiling per 2D cell, walls, crawl handling, vertical-pit flag)
- src/cavemap/symbols.py (current candidate symbols: breakdown blocks, rubble fields, floor/ceiling steps, slope arrows, sediment stipple, and draw_map for rendering)
- scripts/run_symbols.py (one-command run)
- site/draft-vs-hand.png (top: surveyor's hand-drawn Mulberry map; bottom: our automatic draft, same scale and orientation)

DATA (private; never commit, never upload, never put cave names or coordinates in git)
- Eight GLB phone scans: data/private/ian/scans/*.glb (textured meshes, ~270k vertices each)
- Hand-drawn maps as PDFs: data/private/ian-branch/data/real/*/*.pdf (Mulberry, Opa's, Goon, Llewellyn)
- Mulberry alignment already solved: data/private/ian/mulberry_fit.npy = [rotation_rad, cx_px, cy_px, px_per_m, c0x, c0y] mapping our plan frame (points minus min, 0.05 m voxel) onto data/private/ian/mulberry_map150.png (150 dpi render). See how site/draft-vs-hand.png was made from it.

WHAT TO BUILD (in priority order; use your judgment on methods)
1. Work on the mesh, not just sampled points. Use face normals and connectivity to classify surfaces as floor / wall / ceiling (normal z > ~0.6 floor, < ~-0.6 ceiling, else wall, refined by region growing). Current code infers floor and ceiling from per-cell z percentiles, which fails under overhangs, ledges and multi-level spots.
2. Breakdown and rubble from 3D shape: detect blocks as convex protrusions of the floor surface (curvature, local height above a fitted floor, connected components on the floor mesh). Output one plan-view outline per block, sized and shaped like the real rock, not random glyphs. The Mulberry hand map is the target density.
3. Ceiling changes and ledges: where the ceiling height or the wall profile changes abruptly along the passage, draw the standard ceiling-change line with ticks toward the lower side. Ledges and overhangs (wall surface above floor sticking out into the passage) as dashed drip-line segments.
4. Floor changes: abrupt drops and climbs in the floor (the steep climb at the far end of Mulberry is currently lost). Line with ticks on the lower side.
5. Sediment vs rock floor: smooth, low-curvature floor = sediment stipple; the texture/vertex colors in the GLB may help (dark fine sediment vs lighter rock). Keep this a candidate.
6. Vertical pits (Puffball, Goon Cave bottom are flagged "vertical, needs profile view"): produce a simple profile/elevation view instead of a misleading plan.
7. Cross-sections: at a few positions along the passage, cut the mesh with a vertical plane and draw the true section outline (the hand maps draw small section sketches beside the passage).

HOW TO MEASURE PROGRESS
- Keep a side-by-side for every cave that has a hand map: surveyor's map vs our draft, same scale and orientation (Mulberry alignment exists; align the others the same way: scale from the printed scale bar, fit rotation and position on the walls).
- For each symbol type, count how many of the hand map's symbols have one of ours within ~0.5 m, and how many of ours have no hand-map counterpart. Crude numbers are fine; state how you counted. The hand maps were drafted from these same scans, so this measures drafting resemblance, not survey accuracy. Say so in any write-up.
- Nothing may regress on the eight scans: outlines must stay stable (wall area within ~20% across cell sizes 0.08-0.12 m).

CONSTRAINTS
- Work in your own branch or worktree; merge only after tests pass. Claim src/cavemap/symbols.py and any new module via the mailbox before editing (Claude built symbols.py and will stay off it while you hold the claim). Claude currently holds site/index.html; don't edit site/.
- Keep dependencies to what's in .venv (numpy, scipy, scikit-image, open3d, trimesh, shapely, networkx, matplotlib) unless there's a strong reason; say why if you add one.
- Everything is a CANDIDATE symbol the surveyor accepts or deletes. Keep the SVG output layered (walls, breakdown, rubble, floor-change, ceiling-change, slope, sediment, sections) so a cartographer can toggle and edit layers in Illustrator/Inkscape.
- Add regression tests with small synthetic meshes for each new detector.

DELIVER (reply by mailbox id)
- Branch and commits, tests passing count.
- Before/after side-by-side images for Mulberry, Opa's, Goon and Llewellyn (saved under data/processed/, private).
- The per-symbol match counts, and what still looks wrong to you.
- One honest sentence on how close the draft now is to what a surveyor would accept.

Start with (1) and (2): mesh-based floor classification and real rock outlines on Mulberry. That's the most visible gap.
