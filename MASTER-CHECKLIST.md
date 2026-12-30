# Implementation checklist

The handoff §§1–15 governs acceptance. Each unchecked item requires implementation and evidence. Work one slice at a time. See [M0 evidence and decisions](docs/m0.md). M0 is in progress. M1–M7 have not started.

## M0 · Feasibility and setup

[Long-term roadmap](docs/roadmap.md) · [Design proposal](docs/design.md) · [Sprint 1 tickets](docs/sprint-01.md)

Sprint 1 is underway. [Baseline](https://github.com/James-hg/Leetly/issues/1) · [PWA probe](https://github.com/James-hg/Leetly/issues/2) · [Native panel](https://github.com/James-hg/Leetly/issues/3) · [Live integration](https://github.com/James-hg/Leetly/issues/4). See the M0 log for the browser attempt and outstanding hardware checks.

- [x] Inspect repository, host, installed PWA bundle and toolchains. Preserve existing work and create local feature branch and agent guidance.
- [x] Confirm Leetly naming and Git identity. Record browser dashboard decision and manual recovery plan.
- [ ] Confirm production permission boundaries, pairing and retention.
- [ ] Test scoped MV3 in installed PWA with consent. Check SPA navigation, focus, long editor completeness, test runs versus fresh failed and accepted submissions. Verify disconnect and manual path.
- [ ] Prove validated native delivery to island. Reject malformed, oversized, wrong-origin and duplicate events. Document any missing link.
- [ ] Verify native panel alignment, expansion, keyboard focus and no-notch placement on Mac. Check actual external display, Spaces and shortcut conflicts.
- [x] Measure local hint latency, memory and quality on original prompts. Defer heavier review model until needed.
- [x] Exercise the Gradle wrapper, Java 21, pnpm workspace, TypeScript build and SQLite migration/reopen test. Define CI checks.
- [ ] Run remote CI and verify Boot packaging and dashboard dependency pins. Local checks passed from a clean Git archive.

## M1 · Practice foundation (requires M0)

- [ ] Verify canonical links, IDs and difficulties for 150 distinct problems across eight stages (§3). Validate duplicates, prerequisites and shared path history.
- [ ] Build secured local API, SQLite repositories and dashboard Today, Roadmap, Bank and Sessions. Test migrations, offline restart and export/restore.
- [ ] Rank due revisions, primary and alternatives with reasons. Test fixed histories, capacity, hidden patterns, path switching and started-plan preservation without AI.
- [ ] Track one manual session, pause, abandon, correct, review and optimize. Test wall/active totals, interruptions, restart and overlap.

## M2 · Island integration (requires M1 and live M0 findings)

- [ ] Install trusted host and extension. Test authenticated ingestion, wrong session, retries, deduplication, reconnect and manual paste/confirmation.
- [ ] Implement compact, expanded, disconnected and result states, timer, shortcuts, menu, stop/hide and accessible themes. Test focus, monitors and reduced motion.
- [ ] Preserve accepted snapshots. Replay duplicate events for one acceptance. Verify failures, test runs and unreadable editors never imply success.

## M3 · Tutor and review (requires M2)

- [ ] Stream requested conversation with bounded local model, minimal context and hint ceilings 1–5. Test mock provider, leakage, consent, provenance, stale code, cancellation, timeouts and real prompts.
- [ ] Persist review jobs and immutable originals. Validate line ranges, complexity evidence, restart recovery and separate optimization attempts.
- [ ] Save editable versioned takeaways, searchable patterns and confirmed mistakes. Test reuse and private defaults.

## M4 · Adaptive learning (requires M3)

- [ ] Derive mastery, fresh retention checks and configurable revision intervals (§7). Test shared counts and unseen transfer.
- [ ] Implement filtered private analytics with denominators, unknowns and insufficient samples. Test independent rates and run/submission separation.
- [ ] Implement XP ledger, quests, badges, streaks and freezes (§8). Test replay, Vancouver midnight, DST, travel and subtle island feedback.

## M5 · Approved portfolio (requires M4 and destination approval)

- [ ] Preview original summaries, sources, provenance, takeaways, selected metrics and exact diff. Test allowlist against private data and unapproved fields.
- [ ] Generate deterministic index and README. Test duplicate acceptance yields one draft, Git identity, divergence, retries and conflict recovery.
- [ ] Build searchable static showcase with approved progress. Test links, filters, base path, offline private database and approved deployment.

## M6 · Enterprise profile (requires MVP and budget approval before provisioning)

- [ ] Test PostgreSQL/JPA migrations, auth, OpenAPI, Docker and justified RabbitMQ jobs with Testcontainers, retry, dead letters and crash replay. Preserve offline mode.
- [ ] Validate CI, Terraform, IAM, cost estimate, alarms and cleanup. Measure EC2/ECR deployment, health and rollback before considering ECS/RDS/SQS.

## M7 · Optional expansion (requires explicit scope)

- [ ] Validate original variations, visualization, reports and career modules for correctness and transfer.
- [ ] Gate timed mocks, no-assistance assessments, voice and sync separately. Test consent, isolation, deletion and offline recovery.
