# Accuracy implementation verification — 2026-09-28

Implementation revision: `9ea0373` on `main`, following mesh integration `15f19e2`. Both were pushed to the private project remote. Every `src/cavemap/*.py` file in the running checkout was hash-compared with `9ea0373`; unrelated website and Claude map-comparison edits were excluded. The dependency versions are recorded in `requirements.txt`.

## Passed software checks

- `SURVEXLIB=/private/tmp/cavemap-survex-runtime/survex-1.4.22/lib .venv/bin/python -m pytest -q`: **400 passed**, 5.61 seconds, no skips on this machine. The native tests use installed `cavern` and `dump3d` 1.4.22; the temporary runtime location is machine-specific, not a portable install instruction.
- `git diff --check`: passed before freezing.
- Required `scripts/run_synthetic.py 120 0.4` completed, reported its failures and wrote diagnostic outputs. It is an engineering benchmark, not a release approval.
- The real-data command processed a generated closed 20×4×3 m room translated to a nonzero origin. Its five station coordinates matched between CSV and Survex to 1e-8 m in the Python round trip; observed dimensions were 4.0×3.0 m. Separate native tests check centimetre `.3d` precision and asymmetric LRUD.
- The real-data command refused the synthetic meandering trunk with an unsupported final segment and created no output directory. Unsupported areas remained unavailable.
- `validate_draft.py ... --require-navigation` returned nonzero for an intact mesh draft, while separately reporting matching artifact hashes and unvalidated controls/navigation.

The offline review JavaScript round trip and invalid-review rejection are covered by tests. The browser tool rejected a local-file URL, so this session does not claim a fresh browser visual check or a human native-editor acceptance.

## Accuracy status

The four-case synthetic suite compares the old and new extraction code using identical generated input and the same corrected, symmetric, branch-aware evaluator. Every case fails the complete accuracy target. Conservative extension prevents unsupported jumps but worsens coverage on some inputs; do not promote a smaller one-direction p95 as a full-map accuracy gain. Detailed numerical results and remaining work are in [docs/21](../docs/21-accuracy-and-safe-use.md).

The user explicitly confirmed that independent matched measurements are unavailable. No real-survey accuracy, navigation approval, corrected-map acceptance or labor saving has been established. Native syntax checks, within-scan feature geometry, outline stability and fitted hand-map similarity remain distinct evidence types.

## Frozen private mesh replay

`benchmark_mesh.py --scans data/private/ian/scans --out data/processed/accuracy-2026-09-28/released-meshes` completed **8/8** cases at `9ea0373dc166bdcef478c127b8cd7d2ba8a5aa26`. Every manifest records the same committed pipeline source hashes; all artifact checks match. Runtime/memory/stability gates passed. Input names, coordinates and source geometry remain private.

| Case | Seconds | Peak MiB | Plan area spread | Closed sections / 3 |
|---|---:|---:|---:|---:|
| case-01 | 1.28 | 119.9 | 9.88% | 2 |
| case-02 | 18.92 | 437.7 | 6.24% | 0 |
| case-03 | 18.37 | 404.8 | 1.30% | 1 |
| case-04 | 2.31 | 174.0 | 5.78% | 1 |
| case-05 | 7.30 | 232.5 | 5.08% | 0 |
| case-06 | 6.40 | 221.8 | 10.79% | 2 |
| case-07 | 2.23 | 169.4 | 1.09% | 1 |
| case-08 | 9.32 | 264.7 | vertical; plan not applicable | 0 |

The final synthetic replay at the same source hashes again exited **1**, correctly failing all four geometry gates. Its private/local JSON is `data/processed/accuracy-2026-09-28/released-synthetic.json`. Unavailable section areas are intentional evidence gaps, not zero-area measurements.
