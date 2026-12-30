# Leetly product and delivery plan

**Proposed for owner review.** The private handoff governs scope. [Design](design.md) · [Sprint 1 tickets and workflow](sprint-01.md) · [Implementation status](../MASTER-CHECKLIST.md)

## Graduation goal

Open LeetCode, choose an unfamiliar medium problem, reason about it independently, implement and debug it, explain correctness and complexity, then adapt the idea to a different problem weeks later. Leetly should make that progression visible and turn selected work into an honest portfolio. A second outcome is a Java service the owner can explain from database transactions through real deployment and recovery.

Use these measures to evaluate the product after enough practice history exists. Establish a baseline from real sessions before setting targets.

- **Independence** — first unseen medium attempts solved independently divided by first unseen medium attempts with known outcomes and assistance. Show abandoned, interrupted and unknown cases separately. Compare similar topics and difficulty over time.
- **Transfer** — fresh independent successes on unseen variations divided by evaluated variations. Show sample sizes and highest assistance used.
- **Retention** — independent successes on delayed fresh implementations divided by evaluated delayed checks. Show due and skipped revisions alongside this rate.
- **Understanding** — show owner-confirmed explanations, complexity justifications and independent optimization attempts with links to evidence. Keep missing evaluations visible.
- **Trust** — release tests require zero false acceptances, duplicate rewards and private fields in export fixtures. Every displayed review annotation must map to one saved version. Record measured latency and memory on the actual Mac.

## Releases

1. **Feasible companion, M0.** Walk through one real problem and identify exactly what the PWA can observe, what the panel can show, and where the owner takes over. Resolve the integration choice before production coding.
2. **First usable daily practice, M1.** Start from Today, solve in LeetCode, resume after closing the app, confirm the result and see tomorrow's plan. Everything works offline except visiting LeetCode.
3. **Contextual companion, M2–M3.** Follow one practice session from the island, ask a bounded question, review the original and save an editable takeaway. The dashboard can stay closed.
4. **Full learning MVP, M4–M5.** Return for delayed practice, track transfer and independently approve a public solution with a reusable insight.
5. **Engineering and specialization, M6–M7.** Demonstrate measured deployment and recovery. Add optional learning modes when requested.

## Sprint forecast

A sprint ends at a demonstrable outcome. Numbers describe sequence. Re-estimate each round from the previous demo and split large rows before assigning tickets. The two developer columns describe proposed work streams. Each ticket gets its own acceptance tests and PR. The lead owns integration and the release decision.

| Sprint | Milestone | Terra A | Terra B | Demo and exit test |
|---|---|---|---|---|
| 1 | M0 | Chrome PWA and bridge evidence | Native placement and interaction | Observe a real route, trigger the panel, record supported signals and manual gaps |
| 2 | M0 | Java packaging, SQLite and local authentication spike | Next.js compatibility, browser launch and bounded hint experiment | Clean build, pairing and rejection tests, migration recovery, measured model results and approved fallback |
| 3 | M1 | Session API and persisted timing | Today and manual practice controls | Start one verified problem, pause, restart, resume, finish and inspect totals |
| 4 | M1 | Canonical 150-problem catalog and validation | Roadmap, Bank, paths and search | Verify 20/18/14/12/18/18/30/20 unique entries, valid links and shared history |
| 5 | M1 | Deterministic ranking and daily plans | Alternatives, revision queue, history and correction UI | Reproduce a plan from fixed history, preserve started work and restore a backup |
| 6 | M2 | Trusted extension, host and authenticated ingestion | Island session controls and connection state | Route to one active session, reject bad messages and recover after disconnection |
| 7 | M2 | Outcome correlation, paste and immutable snapshots | Shortcuts, menu, displays and privacy controls | Replay a duplicate, a failed submission and an unreadable editor. Hide immediately and resume manually |
| 8 | M3 | Ollama streaming, cancellation and hint policy | Island conversation and follow-ups | Request levels 1–5, enforce explicit exit from independence and recover from model failure |
| 9 | M3 | Durable review jobs and validated annotations | Review, diff and independent optimization | Restart a job, map lines to the correct snapshot and preserve both attempts |
| 10 | M3 | Versioned patterns, notes and mistake records | Takeaway editor, library and mistake search | Edit, deduplicate, find and reuse an insight without exposing the old solution by default |
| 11 | M4 | Mastery and adaptive revision intervals | Fresh revision and topic progression | Revisit after a simulated delay, adjust the plan and preserve distinct counts |
| 12 | M4 | Analytics queries, denominators and filters | Stats views, explanations and empty states | Reconcile metrics with a known history across paths and time zones |
| 13 | M4 | XP ledger, freezes, quests and streaks | Achievements and quiet island feedback | Replay events through Vancouver midnight and DST with exactly one eligible award |
| 14 | M5 | Allowlisted export and deterministic indexes | Private preview, edit and exact Git diff | Block deliberately seeded private fields and reproduce the approved output |
| 15 | M5 | Authorized Git sync, retry and conflict handling | Static catalog, solution, patterns and selected stats | Build without private storage, recover from divergence and verify an approved publication |
| 16 | M6 | PostgreSQL/JPA profile, security and OpenAPI | Docker, Testcontainers and recovery tests | Compare local and deployment behavior against the same fixtures |
| 17 | M6 | Justified RabbitMQ worker and durable retries | CI, telemetry and fault injection | Demonstrate crash recovery and bounded retries with one durable effect |
| 18+ | M6 | Terraform, EC2 and ECR after cost approval | Health checks, alarms, rollback and teardown | Verify cost, rollback and cleanup. Consider ECS, RDS and SQS separately from measured needs |
| Later | M7 | Transfer exercises and specialized modules | Visualizations, reports and optional mock modes | Approve each mode separately, including voice permissions, timing and sync privacy |

## Dependencies and decisions

- Sprint 1 may require the owner to enable the built-in display and personally run or submit code. If evidence is missing, keep the corresponding capability open. If a capability proves unreliable, propose the documented manual fallback and get owner acceptance before M1.
- Sprint 2 must settle local pairing, credential custody, retention and supported toolchains. Choose the event transport from actual streaming and reconnect needs. Keep the browser dashboard decision in [ADR 0001](decisions/0001-dashboard.md).
- Before M3, validate hint quality on representative original prompts and confirm any heavier model. Earlier trials echoed the learner. Keep the roadmap usable with Ollama offline.
- Before M5, confirm public repository, domain, aggregate visibility and hosting. Before M6 provisioning, present region, monthly estimate, budget alarm and destroy procedure. Each approval covers only the named action.
