# Public website — 2026-09-28

Bohdan requested Mailchimp signup, Google Analytics, and a public website discoverable through Google Search. He clarified that he meant Google Search, not Google Sites hosting, and that he does not yet have a Mailchimp signup form or Google Analytics property.

## Published result

- Public website: https://cave-mapping.cherkaibohdan.chatgpt.site/
- Hosting project: `appgprj_6aba9736cc988191aaa8649a66956bd7`.
- Version 1 source commit: `035e1b6a75b4f92a3f6d64f09c79083f77df0687` in the separate hosting source repository.
- Deployment: `appgdep_6aba996103ec819195a427c1c0740d64`, succeeded 2026-09-28; access mode is public.
- The existing Claude artifact is unchanged. This address serves the latest local page and its real interactive example.
- Added page descriptions, canonical URLs, favicon, robots.txt, sitemap.xml, privacy details, and Google Search Console's HTML verification tag.
- Google Search Console confirmed ownership by HTML tag in Bohdan's signed-in account on 2026-09-28. Indexing/submission status is recorded below after the check.

### Vision and milestones update — 2026-09-28

- Version 2 is live at the same public address, with source `beb1bc56a1eb26c53c88bc0ba6585b7618a42679` and deployment `appgdep_6abb285fcd988191b3d5e7d61f2fafd8` (hosting reported `succeeded`).
- The headline is **“Tools for underground explorers.”** The phased explorer-platform vision leads the page, followed by project milestones and the mapping prototype evidence. Mapping is the first implemented technology; expedition records, sharing and landscape analysis are planned or research.
- The six milestones distinguish prepared research, the eight-scan/five-package checkpoint, the September 29 financial review, and uncompleted measurement, timing and customer validation. Later dates were not invented.
- Corrected automatic-symbol, accepted-map and current-customer implications. The current service model and the future platform have separate evidence needs; no prices or internal financial figures were published.
- Retained the same reviewed public assets. No private galleries, source scans, cave names or locations were added. Mailchimp and Analytics remain inactive.
- Checks: HTML IDs and local anchors are valid, local asset references resolve, the staged page matches source, and browser review confirmed the vision-first headings and truthful status labels. Existing desktop layout showed no horizontal overflow. The bundled Sites helper committed, verified the source push and packaged the exact source before native version-save/deploy succeeded.

Only the 14 explicitly listed files in `site/publish.py` are staged for publication. An independent review found no visible cave names, geographic coordinates, station labels, or identifying text in the five used PNGs. The 80,000-point binary is a centered, uniformly normalized display derivative with no source header or metadata. Raw scans, private documents, drafts, unused assets and the private repository history are excluded.

## Integrations: prepared, not active

`site/site-config.js` currently contains empty values. No Mailchimp subscription form is exposed and no Google Analytics tag loads. The privacy page states both are inactive. Never report either as connected before the real account setup and live verification finish.

### Mailchimp activation

1. Bohdan creates/activates his account and completes its required business/profile details. He handles email verification, new password and account terms.
2. Obtain the actual generated embedded form for the intended audience. Verify all required audience fields, consent fields, hidden fields/tags and the required referral badge for a Free account; preserve them in the page. An action URL alone is not the complete account-specific integration.
3. Set the generated HTTPS `/subscribe/post` action in `mailchimpAction`. The current integration normalizes protocol-relative URLs and HTML ampersands and derives the audience's honeypot field from `u` and `id`.
4. Enable the chosen audience opt-in setting. Verify the real signup and confirmation workflow with an explicitly authorized test address; no test subscription was submitted during this session.

Official instructions: [Account setup](https://mailchimp.com/help/create-an-account/), [embedded forms](https://mailchimp.com/help/add-a-signup-form-to-your-website/), [customization and referral badge](https://mailchimp.com/help/customize-embedded-signup-form/), [audience/opt-in settings](https://mailchimp.com/help/create-audience/).

### Google Analytics activation

1. Bohdan sets up his Google Analytics account/property and a Web data stream for the final public website URL, accepting applicable terms himself.
2. Use the actual `G-…` measurement ID as `googleAnalyticsId`. Configure the intended reporting time zone and disable automatic enhanced measurement, especially form interactions/outbound clicks, for the initial page-view-only implementation.
3. The tag loads only after Allow analytics. Preferences are remembered in this browser and synchronized across open tabs. Withdrawal disables measurement and clears this site's prefixed analytics cookies. Advertising features are disabled; configured page/referrer values omit queries and fragments. No email value is sent by this integration to Analytics.
4. Verify the real connection using Google Analytics Realtime after consent. Local mocks are not evidence of received live events.

Official instructions: [Create account, property, Web stream and Google tag](https://support.google.com/analytics/answer/9304153?hl=en).

## Google Search

The public page includes substantive HTML text, an index/follow directive, a crawlable robots.txt and a sitemap. These make it eligible for crawling; publication does not guarantee indexing or ranking. [Google technical requirements](https://developers.google.com/search/docs/essentials/technical).

Use the verified URL-prefix property `https://cave-mapping.cherkaibohdan.chatgpt.site/` in Search Console. Keep the HTML verification tag. Submit `sitemap.xml`, inspect the homepage and request indexing when eligible. [Verification](https://support.google.com/webmasters/answer/9008080?hl=en), [indexing requests and timing](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl).

## Maintenance and checks

Edit `site/`, then run `python3 site/publish.py`. This creates the ignored standalone `site/.publish-workspace` checkout, whose `.openai/hosting.json` identifies the existing hosting project. Reuse that project; do not create a duplicate or publish the root project repository. The authoritative manifest is also retained at `site/.openai/hosting.json`.

The bundled `site-workflow.mjs` helper was unavailable during the initial publication after registration; its plugin directory disappeared. That first publication used a dedicated sanitized Git checkout, a short-lived bearer credential held only in process memory/stdin, a verified source push, a tar containing only `.openai/hosting.json` and `dist/`, and the native save/deploy tools. The helper was available again for version 2 and was used successfully. No source credential was saved in the repository. Use the bundled helper for future updates.

Checks passed: JavaScript syntax; local HTTP 200; all local references for both HTML pages; sitemap XML; staged-file allowlist; independent visual/metadata review; mocked inactive configuration, Mailchimp endpoint normalization/validation, honeypot, consent gating, query redaction, repeat choices, cross-tab withdrawal and blocked local storage. Hosting reported deployment success, and Google independently fetched the page to verify ownership. Live Mailchimp subscription and GA event reception remain untested because accounts are absent.
