# Implementation checklist

The handoff §§1–15 governs acceptance. Each unchecked item requires implementation and evidence. Work one slice at a time. See [M0 evidence and decisions](docs/m0.md). M0 is in progress. M1–M7 have not started.

## M0 · Feasibility and setup

[Long-term roadmap](docs/roadmap.md) · [Design proposal](docs/design.md) · [Sprint 1 tickets](docs/sprint-01.md)

Sprint 1 integration reached the live PWA. Remaining checks are tracked in #2 and #3. [Baseline](https://github.com/James-hg/Leetly/issues/1) · [PWA probe](https://github.com/James-hg/Leetly/issues/2) · [Native panel](https://github.com/James-hg/Leetly/issues/3) · [Live integration](https://github.com/James-hg/Leetly/issues/4). See the M0 log for both live attempts and outstanding checks.

- [x] Inspect repository, host, installed PWA bundle and toolchains. Preserve existing work and create local feature branch and agent guidance.
- [x] Confirm Leetly naming and Git identity. Record browser dashboard decision and manual recovery plan.
- [ ] Confirm production permission boundaries, pairing and retention.
- [x] Verify MV3 app mode, Next Question navigation, rendered line counts, stop and cleanup.
- [ ] Verify focus loss on an open problem, long editor completeness, fresh runs and submissions, disconnect and manual fallback. Sprint 3 observed away-to-focused in the PWA.
- [x] Verify a fixed native message reaches the island. Test malformed, oversized and wrong-origin messages.
- [ ] Verify event replay handling when introducing session events.
- [x] Verify compact and expanded geometry and foreground stability on the built-in display and two external monitors.
- [ ] Check Spaces and shortcut conflicts.
- [x] Measure local hint latency, memory and quality on original prompts. Defer heavier review model until needed.
- [x] Exercise the Gradle wrapper, Java 21, pnpm workspace, TypeScript build and SQLite migration/reopen test. Define CI checks.
- [x] Run remote CI, verify Java 21 jar packaging and test a pinned Next.js production build in Chrome.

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

## Sprint 2 · M0 follow-up

[Scope, evidence and remaining integration decisions](docs/sprint-02.md)

- [x] Evaluate three synthetic Level 1 scenarios with cold and warm measurements. Quality needs further work.
- [x] Verify synthetic browser pairing with the packaged Java service, including replay and rejection paths.
- [ ] Resolve capture retention and the remaining live checks before moving to M1.

## Sprint 3 · M0 follow-up

[Approved scope, retention options and repeatable live checks](docs/sprint-03.md) · [Retention proposal #17](https://github.com/James-hg/Leetly/issues/17) · [Pairing #18](https://github.com/James-hg/Leetly/issues/18)

- [ ] Owner reviews capture retention choices and approves any consequential policy; record decisions in an ADR.
- [ ] Lead repeats pending PWA and physical Mac checks under #2 and #3 and records actual observations and cleanup.
- [x] Verify the pairing prototype and its negative cases. [Probe and results](probes/m0/pairing/README.md).
- [ ] Review remaining M0 evidence and approve any manual fallback scope before M1.
