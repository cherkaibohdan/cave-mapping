# Open and review Terra — 2026-10-19

[Open the running app](https://runner-instrument-mean-reported.trycloudflare.com/) · [Review PR #7](https://github.com/cherkaibohdan/cave-mapping/pull/7) · [See changes](https://github.com/cherkaibohdan/cave-mapping/pull/7/files) · [Source branch](https://github.com/cherkaibohdan/cave-mapping/tree/codex/class-launch-20261019)

The current public app is on `codex/class-launch-20261019`. PR #7 is a draft against `main`; it has not been merged. The old static project website and the advanced private mapping tools are separate entrypoints. The temporary demo URL can change if its tunnel restarts.

## Existing access

The GitHub API confirms `cherkaibohdan` (profile name Bohdan Cherkai) owns this private repository and has admin permission. That account merged PR #6 on October 5. No later pushed work appeared on `main` during the October 19 audit. This establishes repository access, not whether an unpushed local checkout contains further work.

GitHub access and Terra accounts are separate. The public map requires no login. Ordinary Terra signup enables private places, saves, notes and uploads; it does not grant reviewer or Studio access. Ian's deployed owner setup has been completed: the existing one-use invitation was consumed and exactly one admin account exists. Use normal **Sign in** with the password Ian chose; do not reuse or forward the consumed invitation. No other account was promoted and no repository access was changed.

## Run an independent local copy

Use a new directory rather than replacing an existing scientific checkout or its private data. Python 3.12 is the tested local/CI version; no Node build is required to run the app.

```sh
git clone --branch codex/class-launch-20261019 --single-branch https://github.com/cherkaibohdan/cave-mapping.git terra-public-demo
cd terra-public-demo
python3.12 -m venv .venv-public
.venv-public/bin/python -m pip install -r apps/public_explore/requirements.txt
.venv-public/bin/python apps/public_explore/server.py
```

Open <http://127.0.0.1:8781/>. On Windows, use `py -3.12` to create the environment and `.venv-public/Scripts/python` thereafter. Dependencies are deliberately separate from the root scientific requirements. Ignored local records and attachments are created under `data/private/public-explore/`; the deployed database, uploads, sessions and credentials are not in Git.

Optional local campaign rehearsal, using only this local database:

```sh
.venv-public/bin/python apps/public_explore/prepare_oct20.py --origin http://127.0.0.1:8781
.venv-public/bin/python apps/public_explore/server.py --owner-invite your-own-email@example.com
```

Replace the example email with your own. Keep the locally printed one-use link private and open it only on the configured localhost origin. This creates no deployed account or invitation. The local owner can then open <http://127.0.0.1:8781/studio.html?campaign=terra-cavers-oct20>.

## What to review

1. Browse a public visitor site, save it, add a private note and upload a file. Notes are always linked to a place; **My notes** collects those same notes with links back.
2. Create a private place and optionally connect entrance, waypoint and exit points. Lines are sketches; no measured underground routing is claimed.
3. Source/permission details enable **Submit for public review**. A reviewer then explicitly confirms permission and uses **Publish**. Publishing exposes the place geometry and source/access fields. Permission proof and reviewer notes are visible only to the owner and reviewers. Notes/files become visible to other viewers only if separately shared; a shared attachment on a private place is still inaccessible publicly. Previously shared items become public when their parent place is published. Editing a published place returns it to private for review.
4. Photos are supported as place attachments in **My places → open place → Files**, up to 20 MB each. They currently download; inline thumbnail/gallery preview is not implemented. Do not mistake upload support for a photo gallery.
5. Review the prepared campaign, change an offer, compare versions and export reviewed PNG/bundle. Exporting does not publish, contact anyone or establish acquisition results.

See [the class walkthrough](32-class-launch-2026-10-19.md#five-minute-walkthrough) and the [public app README](../apps/public_explore/README.md). Stable hosting and real recovery-email delivery remain prelaunch work. Ian explicitly deferred real-user acquisition; no feedback or customer results were invented. New source collection remains offline and unpublished.

## Audit evidence

At the handoff audit, remote branch and local HEAD matched `6e241a0a21209a914aa4fd8626c2bba8282f2903`; the public app tree matched deployed code `707232449e4649bad0bec7639191a0dc86c130ea` across all 52 files. The [HEAD GitHub check](https://github.com/cherkaibohdan/cave-mapping/actions/runs/39300257677/job/118223288419) passed; both checks for the deployed code passed. Later commits and release evidence are recorded in docs/32 and the PR. No merge, privilege change, invitation regeneration or message to Bohdan occurred.

The later verified release is `498f0ef`, deployed October 19 at 15:11 EDT: 52 source hashes match Git, both GitHub jobs pass, 157 Python tests/16 subtests pass on Windows and Linux, and 14 Node checks pass. The guarded seed correction preserved all non-seed records; the source library is staged separately. See [the deployed checkpoint](32-class-launch-2026-10-19.md#verified-deployed-checkpoint--october-19-1511-edt).


The subsequent taxonomy release is `de47e34` (53 matching deployed source files), adding Lava tube and Catacomb while retaining all legacy types and independent access controls. Both full GitHub jobs pass, 38 focused local type/visual tests pass, and the private changed-offer/export rehearsal still passes. Current source stays on the same branch and PR.
