# Account completion — 2026-11-27

The Account dialog now has two collapsed controls: Recovery code and Delete account. Sign in has a collapsed Use recovery code form. No additional account page or external service was added.

## Recovery

SMTP reset email remains unconfigured on the live beta; no mail credentials or new mail provider were invented. The service reads an optional Terra mail environment file, but its active session response reports email recovery unavailable. The new recovery option is a genuine alternative **for users who previously saved their code**, not a way to recover an existing lost password without any proof.

A signed-in user confirms the current password to generate a 256-bit code. Creating another code replaces the old one. Only a SHA-256 digest is stored. The plaintext is returned once with no-store API headers and is removed from the page when Account closes, the account changes or the page unloads. Late generation responses are ignored after closing the dialog. No local storage is used.

Recovery needs the account email, saved code and a new valid password. The transaction consumes the code, removes other sessions and outstanding email-reset tokens, and establishes a new session. IP and email-plus-IP limits apply, so a stranger at another address cannot lock a known email out. Invalid codes and unknown emails return the same failure. Ordinary password changes preserve the saved backup code; replacing or using the code, and email reset when configured, invalidate it. No email was sent by this work.

## Account removal

Removal requires an authenticated session, the ordinary CSRF/origin checks, current password and explicit permanent-deletion confirmation. The account's notes, files, observations, private drafts, sessions, reset/recovery credentials and private detector records are removed. Original attachment bytes and public image derivatives are removed from active storage when the operating system allows it; storage backups retain their existing lifecycle.

Published place/source records remain without the deleted account. Publication-permission text and private source excerpts are removed from retained records. Other people's notes and files are preserved. If their records depend on a withdrawn/private parent, a generic hidden parent keeps those references without retaining the deleting owner's source text or coordinates. Those contributors can still recover their own observations/files via the existing personal/export endpoints. A non-login internal Deleted account identity is used only where the evidence schema requires a non-null owner. It has no usable password, sessions or recovery code; deleted roles are excluded from login, session lookup and password recovery.

Reviewer references are cleared before deletion. Optional raw-evidence and terrain records are handled even when their interfaces are disabled. Optional sales child records are removed only for the deleting customer, preserving other customers. Unlinked marketing form submissions are not assumed to belong to an account merely because someone registered that email.

## Integration

- Load `account_actions.css` and `account_actions.js` after `app.js`.
- `TerraAccount.sync(session)` uses `recovery_code_available` and signed-in `recovery_code_configured` flags.
- `TerraAccount.authMode(mode)` hides recovery during registration or email-link reset.
- The module dispatches `terra:account-changed` with `detail.action` equal to `recovered` or `deleted`; the main app clears old private UI state, refreshes the session and opens Map.
- No change to existing password settings or separate navigation is required.

## Verification

`test_account_actions.py`: **13 tests passed**, covering wrong password/confirmation/CSRF, hashed recovery storage, restart, replacement, single use, old-session invalidation, missing-account equivalence, rate limits without cross-address lockout, password-change/email-reset interaction, removal of persisted preview data and file bytes, preservation of another contributor/customer, reviewer removal, foreign-key integrity and rejection of malformed legacy file paths.

`node --check apps/public_explore/static/account_actions.js`: passed. Browser layout and full-suite verification remain with the release task. No real user account was deleted, no production data was changed, and no external mail was sent by this subtask.
