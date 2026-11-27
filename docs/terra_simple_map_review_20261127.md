# Terra main-map review — 2026-11-27

Reviewer: Codex subagent, independent review of the root integration; author of the new source-map module. This is not a Claude review.

## Result

No remaining material blocker found in the reviewed navigation, source overlay, session handling or private observation flow. Browser verification and deployment verification remain with the lead agent.

## Scope inspected

Reviewed the current changes in `app.js`, `index.html`, `catalog.js`, the observations redirect/security policy in `api.py`, and the new `source_areas.js` / `source_areas.css`. The karst provider's data accuracy and collection volume are outside this review.

## Findings and repairs

- General source circles could remain visible after navigating to unrelated detail/editor pages. Root now synchronizes source layers on every route.
- Source detail titles were overwritten by the root router. Root now preserves the source title with the same guarded return used for catalog detail.
- A previous account's cached private source rows could appear during logout before the replacement request. The module now requires the cached account identity to match the active session before rendering or fitting bounds.
- Saved's Fit map included source areas that Saved did not display. Bounds now exclude routes without source areas; My places includes only owned areas.
- A completed observation deletion could replace a detail page opened while deletion was running. The module now checks route/session context before rendering its result.
- Map picking now has a cancellation action. Nonfinite and polar coordinates are excluded from source rendering to avoid invalid Leaflet bounds.

## Evidence

`node --test apps/public_explore/test_source_areas_ui.cjs`: 7 tests passed, 0 failed. Cases cover public source/filter behavior, selected-circle lifecycle, logout cache clearing, late account response discard, late detail navigation, Saved/My places bounds, and private observation persistence after attachment failure.

`node --check apps/public_explore/static/source_areas.js`: passed.

These are lifecycle/plumbing tests using a small DOM/map harness, not evidence of visual browser quality or real map-provider availability.

## Limits

- A source access category is not inferred from free-text source summaries; selecting a structured access filter excludes source areas.
- The source list loads at most 2,000 areas, draws at most 750 in-view areas, and shows at most 30 cards. The current small reviewed public set fits within those limits. Larger imports will eventually need server-side viewport/search pagination.
- Source areas are not saved favorites. Private observations, attachments and publication review remain available on each source detail. No new advanced discovery form is exposed in the main UI.
- Source snapshots and original attachments remain subject to existing server authorization. Public observation coordinates remain generalized by the existing API; original coordinates are private.
