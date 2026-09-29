# Implementation sprint — 2026-09-23

## Continued implementation — 2026-09-28

Bohdan explicitly resumed work for both reviewed map drafting and navigation, and confirmed no
matched independent measurements are available. The previous committed mesh work has now been
integrated onto main with current import fixes and new measurement safeguards. See
[docs/21](21-accuracy-and-safe-use.md) for the delivered workflow and measured failures. The eight-hour
window below describes the historical 2026-09-23 sprint, not a timer or completion claim for this session.

Bohdan directly authorized proactive software implementation for eight hours, superseding the previous engineering pause. Work began at approximately 00:44 EDT (04:44 UTC); the working stop/review point is 08:44 EDT on 2026-09-23. No purchases, public data publication or external customer outreach are part of this authorization.

## Product and business intent

Start with a map draft surveyors can inspect, edit and finish. Build trust through visible provenance, uncertainty, usable exports and measured correction effort. Once paid jobs demonstrate repeat value, approach organizations with larger mapping requirements. These are the strategy and hypotheses; demand and profitability remain unproven.

## Work split

- Codex: isolated branch `codex/mesh-draft`; mesh classification, geometry-derived candidate objects, exact sections/profile, layered editable output, integrated command, benchmark harness and evidence.
- Claude: existing outline and Survex import fixes; requested point-cloud section-area and branch-distance evaluator repairs (g-037); private pitch publication remains with Claude.
- Independent Codex workers: bounded mesh geometry and section modules with synthetic tests. Root integrates and checks whole-product behavior.

## Sequence

1. Freeze baseline and acceptance targets (docs/18).
2. Build a bounded mesh path and geometric primitives with analytic tests.
3. Integrate actual candidates, SVG/JSON and a local one-command workflow.
4. Run all supplied private meshes; inspect maps and profiles, compare the available same-scan hand maps without calling them survey truth.
5. Repair failures, verify native workflow and capture reproducible results.
6. Merge only checked commits; hand Claude exact revision, commands, outputs, failures and next actions.

## Evidence discipline

Keep hypotheses, proposed targets and measured results separate. Do not increase apparent symbol density using invented glyphs. A missing or ambiguous feature should be visible as uncertainty or an omission. Record observed scale/frame assumptions. Preserve the original mesh frame; any registration must be explicit and reported.
