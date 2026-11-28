# Terra class release — 2026-11-28

The live map now has **33 reviewed search areas**, up from six. The added batch has 15 approximate areas read from an official NPS map and 12 areas derived from published surface approaches. Original documents, radius methods and access/closure labels remain attached. The 540,016-entry point catalogue is preserved separately.

The [reviewed public source batch](../notes/ian/public-source-pilot/reviewed-circles-20261128.json) contains only operator-published sources and planning locations. It contains no private cave/ranch data or account credentials. [The source review](terra_source_circle_expansion_20261127.md) records the map inputs, uncertainty allowances, source links and diagnostic failures. The existing 568-source cache yielded 15 explicit distance clues after the parser improvement, previously seven. Those counts describe extraction, not field discoveries.

## Simple workflow

- Open a source circle on Map, then expand Sources and location estimate for the original map/page and radius basis.
- From a catalogue detail, Make search area creates a private draft with its source retained. The initial radius is explicitly a user-chosen search buffer, not inferred source accuracy. Save and edit in the same sidebar.
- Owners can edit private circles with version checks. Public/pending circles require explicit withdrawal first. Shared geometry stays fixed when other contributors have observations, preventing private-location inference. Existing observations and files are preserved.
- The existing Access filter now includes source circles. Shared landmarks use one count marker linking to individual areas.
- Account has collapsed recovery-code and removal controls. Recovery needs a code saved beforehand; email reset is still unconfigured. Removal requires the password and explicit confirmation, preserves other contributors and anonymizes retained published records.

No discovery/scanning page was reintroduced. Terrain and the newer karst layers remain; Bohdan's advanced mapping code remains intact.

## Evidence

**395 Python tests and 16 subtests passed; 35 JavaScript tests passed.** Independent review reproduced and repaired a stale password-change race and late account-module initialization. See [the review](terra_circle_class_review_20261127.md) and [account semantics](terra_account_actions_20261127.md).

The staged HTTP workflow passed circle creation, editing/stale-write rejection, file privacy, recovery/session revocation, replay rejection, and deletion of disposable test accounts while preserving another account and public sources. No real account was deleted. The real browser rehearsal passed the Mushpot source/map view, prepared private note/file, catalogue-to-private-circle creation, radius editing, reload persistence and logout privacy. Account controls were inspected without changing the demonstration account's credentials.

The class Word report was revised on November 28 and all five rendered pages visually inspected. Its finance section and workbook are unchanged. The fresh backup restores 33 public circles, a clearly labelled 2,304-entry catalogue sample, private demonstration observations/files, notes and historical raw records. Guest access to the private attachment is blocked.

Container packaging now includes the account module, and packaged-startup checks cover the new scripts. CI receipts are retained with the release evidence.

## Deployment

Live: <https://runner-instrument-mean-reported.trycloudflare.com/>. Reversible release: `circles20261127a`. Previous release: `simple20261127b`. A full data backup was taken before switching; new circles were added in one reviewed, idempotent transaction without overwriting existing areas. The prepared Mushpot note and file explicitly claim no field visit.

Branch: `codex/circle-class-ready-20261127`, draft PR 15. No merge, paid commitment, external mail or private-data publication occurred. Claude authentication remains expired; independent Codex review and actual tests were used.

The remaining limits are source/field accuracy, partial detailed karst coverage, a temporary public hostname and absent SMTP configuration. Saved-code recovery is usable; it cannot recover an old lost password for someone who never saved a code. User feedback, actual costs and discovery accuracy remain unverified rather than invented.
