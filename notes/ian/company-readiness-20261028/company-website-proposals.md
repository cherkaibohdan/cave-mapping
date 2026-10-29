# Website review proposals (for Ian's review; not implemented)

> Static review proposals, not verified live-site findings or an authorization to change anything. Current hosting/recovery status remains unknown. Root's [verified readiness note](../../../docs/35-company-readiness-2026-10-28.md) qualifies the evidence; any deletion procedure needs an actual isolated data/attachment test before use.

Claude Code, 2026-10-29. These are proposals only: no appearance, text, navigation, behaviour, backend or data has
been changed. Everything comes from reading this snapshot, not from loading the live sites, whose current
availability is unknown.

"The website" means two things here:
- the **static project site** (`source/site/`, published at `cave-mapping.cherkaibohdan.chatgpt.site`, `docs/20`)
- the **public exploration app** (`apps/public_explore/static/`)

There are five proposals, all small, with no redesign, AI features, underground LiDAR or scraping. Numbers 1–4
should precede the Nov 5 public launch (`retained-syllabus.txt:115`, `:89`). Number 5 is optional.

---

### 1. Put the launch on a stable address, with working password recovery. Must precede launch.
- **Issue / source:** the app links point to a temporary Cloudflare quick-tunnel host that changes on restart
  (`START_HERE.md:7`, `README.md:3`, `docs/32:44`). `TODO.md:38`, `:41` and `:44` list a stable domain and verified
  recovery email as still open. The demo services were observed inactive.
- **User impact:** shared links stop working. Users who forget a password have no recovery: the forgot-password
  button is hidden when no mailer is configured (`index.html:127`; `api.py` `smtp_mailer`).
- **Smallest change:** no change to app code. A human chooses the host/domain and the SMTP account; then deploy the
  existing app with `TERRA_ORIGIN` and `TERRA_SMTP_*` set.
- **Validation:**
  - Reach the URL from two outside networks.
  - Request a real reset email to an authorized address and complete the reset.
  - Restart the service and confirm data persists.
  - Rerun the existing deployed-check list (`docs/32:93`).

### 2. One public entry point: the static site should point to the free beta. Must precede launch.
- **Issue / source:** the static site leads with the platform/mapping vision and has no link to the app; I found no
  link to the app or beta in `source/site/*.html`. Its signup form depends on Mailchimp, which is not active
  (`site/privacy.html:20`, `docs/20:28`). The app is the product being launched.
- **User impact:** a visitor arriving from search or a class link finds nothing to use, and the two pages describe
  different offers.
- **Smallest change:** add one sentence and one link near the top of `site/index.html`, for example: "Terra's free
  beta is open: browse public underground places and keep private notes." → stable app URL. Keep the existing layout
  and claims. Optionally do the same in reverse: add an "About" link from the app's Sources dialog to the site.
- **Validation:** check the link resolves on the deployed site, check its wording against the free-beta disclosure
  (`marketing.py` `DISCLOSURE`), and run the site's existing anchor/asset checks (`docs/20:22`).

### 3. A visible help/feedback path in the app. Must precede launch.
- **Issue / source:** the only route to feedback or help in the main app is a "Feedback" link at the bottom of the
  **Map sources** dialog (`static/index.html:210`). Launch requires working support (`:115`).
- **User impact:** a new user with a problem has no obvious place to ask, and support requests never reach the
  operator records.
- **Smallest change:** add a "Help / feedback" link to the existing Account dialog (`index.html:132-160`), pointing
  to the existing `join.html?campaign=terra-beta` form. This adds no new header navigation and no new backend.
- **Validation:**
  - Signed in and signed out: open the link, submit an anonymous response, and confirm it appears in Studio.
  - Check that it is marked Test when sent from the owner account.
  - Run the existing marketing tests.

### 4. A data/privacy notice and a real account-deletion route. Must precede launch (process first, UI optional).
- **Issue / source:** the app stores accounts, private places, notes and files, but its only privacy text is two
  lines in the Sources dialog (`index.html:206-209`). There is **no account-deletion endpoint**: no
  `DELETE FROM users` or similar in `apps/public_explore`; only export (`/api/export`). The syllabus asks that
  customer data and ongoing obligations be addressed before launch (`:89`).
- **User impact:** users can't find out what is kept or how to remove it. Founders then handle deletion requests ad
  hoc against the live database.
- **Smallest change:**
  - (a) A short `privacy.html` in the app covering:
    - what is stored
    - that map tile providers receive the user's IP address and map area
    - that private items stay private unless shared
    - the free beta, with no payments
    - how to request deletion through the help path in proposal 3

    Link it from the Account dialog.
  - (b) A documented operator procedure, or a guarded admin script, that deletes a user. The existing
    `ON DELETE CASCADE` foreign keys already cover sessions, places, notes, files and saves. Note that sales/lead rows
    reference `users` without cascade; this needs deciding before any sales rollout.
- **Validation:** on a disposable store, create a user with a place, note, file and save; run the deletion; confirm
  those rows and the uploaded file are gone and other users' records are intact; confirm `/api/export` for another
  user is unchanged.

### 5. Optional: the same safety line in the catalog list, and confirm the catalog's status
- **Issue / source:** the open-data catalog (645k records as reported, `docs/34:68`) includes mines, adits and shafts,
  and is **on by default** (`index.html:85`). Its detail view warns that a pin doesn't mean entry is legal or safe
  (`catalog.js:493`). The list rows (`catalog.js:279`) don't carry that warning. Positional accuracy varies by
  source (`docs/34:94`). Whether the catalog is deployed on the current site is unknown.
- **User impact:** someone scanning the list may read an abandoned-shaft entry as a destination before opening its
  detail view.
- **Smallest change:** show the existing warning sentence once, above the catalog list, using the same text. Before
  launch, Ian should explicitly decide whether the catalog layer ships on by default, off by default, or not at all.
- **Validation:** visual check at desktop and phone widths, with no overflow; the existing catalog tests still pass.

---

**Not proposed:** a visual redesign, changes to map/editor layout, LiDAR or underground features, broad imports,
analytics or Mailchimp activation (those need founder accounts first, `docs/20`), or enabling the sales preview on
the public site. Sales stays default-off until Ian reviews it, and if enabled it should be free-only
(`sales_enabled=True`, never `sales_demo` publicly).
