# Sprint 3 · M0 pairing, retention and live checks

This approved round continues M0. It does not authorize a production retention policy or M1 implementation. The lead coordinates the live session and reviews and integrates each ticket using the [working agreement](sprint-01.md).

| Owner | Scope | Evidence and completion |
|---|---|---|
| Terra A · [#18](https://github.com/James-hg/Leetly/issues/18) | Pairing prototype | Exercise the packaged service and browser pairing, including expiry, replay, cross-origin requests, restart and revocation; report limitations. |
| Terra B · [#17](https://github.com/James-hg/Leetly/issues/17) | Capture retention proposal and repeatable checks | Present options, trade-offs and decisions for the owner; document how to repeat the pending PWA and physical Mac checks. This is a proposal, not an implemented policy. |
| Lead · [#2](https://github.com/James-hg/Leetly/issues/2), [#3](https://github.com/James-hg/Leetly/issues/3) | Owner-coordinated live checks | Record actual observations and cleanup, keep unavailable checks open, review both PRs and verify issue closure only when their criteria are met. |

Each ticket has an isolated branch and PR. Run relevant automated checks, inspect the diff and CI, and distinguish fixture results from live evidence. The lead retests the combined work, records decisions and reports unresolved gaps before proposing the next sprint. No live check is claimed by this document.

## Retention proposal for owner review

**Recommended default for owner approval:** keep minimal problem and session metadata while connected; capture code only on request, hold it in memory and discard it at the end of the request or session; save an original locally only after explicit confirmation of the snapshot and outcome; preserve assistance provenance independently of code snapshots; and disable screenshots by default. This is a proposal, not an implemented guarantee. The owner can choose alternatives below and must still decide retention bounds, deletion and backup behavior.

The handoff requires local, bounded context, a clear retention policy for optional snapshots, immutable original submissions and preservation of assistance history. It does not prescribe a duration for temporary captures. These options need an owner decision before implementation; none is adopted here.

| Material | Options and trade-offs |
|---|---|
| Transient problem and session context | Keep only in memory until stop or session end, minimizing residue but losing recovery after a crash; alternatively persist a bounded local draft for recovery with an explicit expiry and deletion control. A crash can leave persisted drafts until cleanup runs. |
| Code captured for a requested hint | Use an in-memory snapshot for the request and discard it afterward, minimizing retained code but preventing later line-specific review; alternatively keep a local bounded snapshot linked to that interaction with an explicit expiry and deletion control. Do not capture unrelated code or send it to a remote provider without separate consent. |
| Accepted original | Ask for explicit confirmation of the observed result and snapshot before retaining an immutable original locally; alternatively allow manual paste and confirmation when capture is unavailable. An original retained for review must remain distinct from later edits and optimization. Retaining an original does not authorize publication. |
| Assistance and session history | Preserve the history needed to distinguish independent and assisted work, with user-visible correction and deletion controls. Deleting a code snapshot must not silently turn an assisted attempt into an independent one. Decide the scope and duration of history and how deletion affects dependent reviews before implementation. |
| Optional screen captures | Prefer no screenshots; if enabled with explicit screen permission, capture only the selected window when needed. Decide whether to discard immediately after processing or retain bounded local snapshots with a visible expiry and deletion control. Screen permission alone is not approval for remote transfer or indefinite retention. |
| Backups and exports | Decide whether retained private material enters opt-in backups, and how deletion applies to existing copies. Public export requires its own allowlist, exact preview and approval; private captures and chat are excluded. |

**Decisions needed:** choose default capture mode and retention periods or bounds; determine whether crash recovery may persist transient context; define confirmation, deletion and backup behavior for originals, dependent reviews and assistance records; and decide whether optional screen snapshots may ever be retained. Specify behavior on stop, session end, crash, restart and explicit deletion, including what remains in backups. Record approved consequential choices in an ADR with their reasons and trade-offs. Until then use manual paste and result confirmation as the fallback, and do not treat this proposal as a shipped guarantee.

## Repeatable live checks

The lead coordinates one approved session on the actual installed Chrome PWA and physical Mac. The owner controls Run and Submit. Use synthetic, non-sensitive code of known full length, save current work first, and do not record source, account details, private test data or screenshots in the repository. Record versions, display configuration, date, observed result and pass/fail/untested for each check. A fixture pass is not a live pass.

1. Follow the [temporary probe setup and cleanup](m0.md#repeating-the-temporary-probe). Confirm the expected extension ID and host registration, and note the initial Chrome Developer mode setting. Stop if the expected environment cannot be established.
2. In the installed PWA, navigate between two problems and compare the reported route and focus with the visible page. Switch focus away and back; record whether each change is reflected. Exercise the stop action and confirm the badge disappears.
3. Enter the known long sample. Compare its known full line count with the displayed rendered-line count at the top, middle and bottom after scrolling. Record each count and whether editing is disrupted. Rendered lines are not proof that complete source can be extracted; if completeness is uncertain, require manual paste.
4. With the owner operating the controls, observe a fresh Run and, only if naturally available and authorized, fresh failed and accepted submissions separately. Record whether each visible label changes and whether it is fresh or potentially historical. The probe reports candidate submission labels, not positive run detection; verify a Run does not imply acceptance. A run, timeout, stale label or absent signal is never acceptance. If an outcome is unavailable, mark that case untested and use explicit manual confirmation.
5. Exercise connection failure or removal only as the probe permits, observe the reported disconnect and verify the manual fallback remains necessary. Do not claim a production fallback is implemented based on the probe.
6. On the physical built-in display and any available external displays, check compact and expanded positioning, physical notch clearance, foreground app and ordinary typing. The panel exits after three seconds and compares foreground transitions with a fixed initial process ID. Use a same-app Space transition within that window, or plan a separately reviewed longer diagnostic before interpreting a result; record each available configuration and leave unavailable hardware or shortcut-conflict checks open. Do not register global shortcuts merely to complete this check.
7. Remove the temporary extension and native registration, restore the original Developer mode setting, and verify removal. Record any cleanup failure and resolve it before declaring the session complete.

Update [M0 evidence](m0.md) and the checklist with observations only after the session. A failed or untested check remains open on its corresponding issue; repeat as needed rather than inferring success.
