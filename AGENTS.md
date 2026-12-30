# Project instructions

Read AlgoForge-Claude-Code-Handoff.md in full before implementation. It supersedes earlier plans. Check nested instructions, Git status and MASTER-CHECKLIST.md before editing. If the handoff is missing, request the private copy. Never publish it by default. Ask the owner about conflicts and consequential decisions. Record approved architecture choices in short ADRs with reasons and trade-offs.

## Delivery

- The lead proposes each sprint and its tickets for owner approval before work starts. Follow the [sprint workflow](docs/sprint-01.md) for two Terra developers, isolated worktrees, one PR per ticket, lead review, fixes, verified closure and a stop for the next approval. Check the approved scope before GitHub writes.

- Work in milestone order (§13). Gate implementation on M0 evidence from the actual Chrome PWA and Mac. Keep disposable experiments under probes/. Update the checklist, setup docs and evidence after each slice. Distinguish fixtures, live tests, pending work and measured results.
- Prefer small idiomatic functions and feature packages, direct dependency flow and concise comments about trade-offs. Explain major concepts to the owner. No unnecessary layers, empty scaffolding, invented metrics or concealed provenance.
- Use feature branches, review diffs, verify configured identity and destination, make small logical commits and use PRs with scope, tests and limitations. Preserve existing work. No force pushes, routine AI trailers or branding. Obtain approval before changing remotes, visibility, publishing or incurring costs.

## Product and architecture

- Solve, run and submit manually in LeetCode. No editor, judge, auto-submit or live interview assistance. Elapsed time only. Keep practice labels hidden. AI stays silent until requested. Enforce hint ceilings (§5), preserve assistance history, immutable originals and independent optimization. Never infer acceptance from a timeout, a test run or AI.
- Follow §§9–10. Java 21 Spring Boot modular monolith, Gradle wrapper, JDBC/SQLite/Flyway, Spring Security, validated versioned API, authenticated real-time events. Keep durable effects transactional and idempotent. SwiftUI/AppKit island, TypeScript MV3 through trusted Native Messaging, pnpm Next.js private dashboard and separate static showcase. One bounded local Ollama model at a time. Defer PostgreSQL/JPA, brokers and AWS to M6.
- Keep runtime data outside Git. Bind only to loopback, authenticate per installation, restrict origins/extension ID, validate size/schema/event/session and distrust page/model input. Never execute it. Avoid secrets and code in logs. No cookies, hidden tests, private APIs, clipboard monitoring or unrelated capture. Require consent for screen access, remote AI or sync. Provide visible disconnect, stop and manual fallback.
- Publish only explicitly approved allowlisted files and aggregates after preview and diff. Preserve authorship and assistance labels. Exclude proprietary content, chat, secrets and private history.
- Apply §14 gates. Use synthetic fixtures and mock AI, integration tests for persistence and APIs, real platform checks separately. Report failures and unverified behavior.
