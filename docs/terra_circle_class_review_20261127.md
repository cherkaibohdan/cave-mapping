# Terra class build review — 2026-11-27

Independent Codex review of the new account flows and root map integration. This is not a Claude review. The reviewer authored the source-circle edit module, so that module is excluded from the independent-review claim.

## Reproduced and repaired

1. **Stale password changes could defeat recovery.** The existing password endpoint captured its actor before awaiting the request body and did not recheck the stored password before writing. A controlled second request recovered the account while the first request was paused; the stale password change then returned **200** and created a new session. The same sequence after account deletion raised a foreign-key error. Both pre-repair regression cases failed as expected. The approved repair adds `BEGIN IMMEDIATE` and compares the current stored hash before updating. Both cases now return **401** without restoring access.
2. **Recovery UI could disappear when its script loaded late.** If the first session response finished before the account script attached, its empty initial sync hid recovery-code use. Root exposed the existing session snapshot, synchronized it when opening authentication, and the account module now initializes from that snapshot. The independent UI regression passes with session data already available before script execution.
3. **Recovery rate limits could let another address block an account.** The account author changed the email rate-limit key to include the requesting address. This review verified the resulting code; the separate author test covers that behavior.

## Evidence

- The three new independent API regressions cover recovery and deletion during an in-flight password change, plus successful ordinary password changes. Ordinary password changes intentionally retain a saved recovery code; recovery consumes it.
- Combined account/review API suite: **16 passed** after repair.
- Independent account UI suite: **3 passed**, covering late module initialization, a response arriving after Account closes, and clearing a displayed code/password fields when the account changes.
- Existing account tests cover deletion of private data/file bytes, preservation of other contributors' records and attachments, anonymized published parents, non-login tombstones, and optional sales-table foreign keys. Code inspection found no additional blocker in that scope.

The catalogue action retains source provenance, declares its initial radius as a user-selected search buffer, creates a private area, and keeps coordinates out of the new-area URL. Public/pending circle edits require explicit withdrawal. Browser and staged/live deployment verification remain the lead agent's responsibility.
