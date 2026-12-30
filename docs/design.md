# Leetly design proposal

[Roadmap](roadmap.md) · [First sprint](sprint-01.md)

## A practice session

1. Today presents one recommendation, a reason such as “You solved two similar exercises independently last week”, alternatives and due reviews. Explain only facts supported by history. A new learner starts with one approachable verified exercise. Independent and mixed practice conceal patterns and tags.
2. Start opens the canonical LeetCode link. When the session binding is uncertain, offer “Use this problem” or “Keep current session”. Opening another tab never ends the first session.
3. The island displays elapsed time and a short title. Pause stops active time. Away detection is configurable. On restart, offer a correction for uncertain gaps and show how the total changes before saving.
4. Ask opens the conversation. Start with a question about the learner's reasoning. Show what context is available and when it was read. If incomplete, offer paste or continue with the learner's own description.
5. A failed submission records its observed outcome. Debugging help requires a request. After acceptance, save the matching source or ask for a pasted original. If a version is uncertain, request confirmation before attaching it.
6. Review shows exact line evidence and trade-offs. “Try optimizing” creates a separate attempt. Save a takeaway, schedule a fresh implementation and return to Today. Publication starts from a private draft.

## Native island

Use SwiftUI for content and AppKit for panel level, screen coordinates and focus. Prototype the following layouts with real display measurements. Allow a compact width around 300 points and expanded width around 410, constrained to usable bounds. On a notch display, keep interactive content outside the camera exclusion area. On a rectangular display, center the capsule at the chosen screen's top. Offer placement adjustment, per-screen selection and a menu bar fallback.

| State | Visible content | Interaction and exit |
|---|---|---|
| Idle | Readiness or next problem | Open Today or start |
| Practicing | Short title, elapsed time, pause state | Hover previews controls without activating the app. Click or shortcut expands |
| Expanded | Pause/resume, finish, next, revision, ask, privacy | Escape collapses and returns focus. Keep typing in LeetCode until explicit input |
| Asking | Context status, hint ceiling, streamed answer, follow-up field | Explicit text focus, cancel generation, retry or collapse |
| Failed | Outcome and optional debug action | Dismiss to practice |
| Accepted | Brief acknowledgment, snapshot status, review action | Enter review or finish |
| Reward | One short acknowledgment | Coalesce and dismiss without interrupting input |
| Disconnected | Last confirmed state and manual controls | Reconnect, select problem, paste, confirm outcome or stop |

A single stop action immediately ends observation. Hide for interviews. Test full-screen Spaces, monitor removal, reduced motion, VoiceOver, keyboard traversal, Escape, ordinary Option-key typing and conflicts before enabling shortcut defaults. During practice use quiet transitions and reserve animation for user actions and brief feedback.

## Private dashboard

Default browser, local Next.js, TypeScript, Tailwind, shadcn/ui and Recharts. Start with a text-first Today view. Group the navigation into Practice, Learn, Progress and Settings. Provide a command palette with discoverable keyboard equivalents. Collapse navigation on small screens and stack review panes when side-by-side reading becomes cramped.

```text
Today                  Software Engineering ▾       Island connected
────────────────────────────────────────────────────────────────────
Practice     Continue practice                       Due for revision
 Today       Running Sum of 1d Array                 [Review queue]
 Roadmap     Easy   ·   elapsed 12m
 Bank        [Resume in LeetCode]  [Pause]            Today
 Sessions                                            Active time
             Other choices                           Completed work
Learn        [Choose another] [Enter problem URL]     [Session history]
Progress
Settings
```

Illustrative practice state only. Show the active session above recommendations. Empty states explain the next available action. Keep product navigation stable as features arrive.

- **Practice** — Today, Roadmap, Bank and Sessions. Roadmap exposes prerequisites and topic names deliberately. The path switch changes ranking while preserving one shared history.
- **Learn** — Review, Knowledge, Mistakes and Revision. Review pairs numbered original code with selected feedback. Selecting an annotation scrolls to its validated range. A snapshot selector identifies original, improved and reference-assisted versions. The takeaway editor captures recognition signals, mental model, complexity, pitfalls, personal insight and a transfer exercise.
- **Progress** — Stats, Achievements and Publishing. Put metric definitions, sample sizes and filters near charts. Show frozen days distinctly. Publishing previews the exact files, provenance, aggregates and diff. A changed draft requires renewed approval.
- **Settings** — AI, permissions, active time, shortcuts, paths, Git and privacy. Show connection status, stored data, capture scope, export, restore and deletion controls.

Proposed visual direction uses dark graphite and warm light surfaces, a teal primary action, amber for attention, and concise text with icons for status. Use system sans on Mac, a readable sans on the web and monospace for code and time. Test contrast, zoom, focus visibility and chart alternatives. Review compact, expanded and disconnected island mockups plus Today and Review wireframes with the owner before visual polish.

## Public showcase

Static Next.js pages from approved Markdown, source and JSON. Start with the journey and searchable catalog. Filter by topic, difficulty, language and date. Each solution begins with a reusable takeaway and recognition cues, then the original summary, link, approach, accepted code, complexity, optional improvements, trade-offs and assistance labels. Add approved statistics, pattern library, learning log, About and GitHub links. A clean static build must work without the private database.

## Technical boundaries

```mermaid
flowchart LR
  P[LeetCode PWA] --> E[Scoped MV3 extension]
  E --> H[Native Messaging host]
  H --> J[Java 21 Spring Boot]
  I[Native island] <--> J
  D[Private browser dashboard] <--> J
  J <--> S[(SQLite)]
  J <--> O[Local Ollama]
  J --> A[Private preview and approval]
  A --> G[Allowlisted Git export]
  G --> W[Static showcase]
```

- **Identity and trust.** The host checks extension ID, schema and size. The service validates installation credentials, origin where applicable, event ID, version and active session. Bind to loopback. Proposal for review in M0 is Keychain-backed credentials and an explicit short-lived browser pairing exchange. Keep secrets out of URLs, bundles and logs.
- **State ownership.** Java owns sessions, plans and outcomes. SQLite migrations enforce canonical IDs and uniqueness. Store raw events and correction provenance. A transaction records the event, applies the state change and enqueues necessary durable work. A retry returns the prior effect. Clients refresh persisted state on reconnect.
- **Timing.** Idle → practicing ↔ paused → reviewing ↔ optimizing → completed. Allow abandonment and interruption. Compute active time from nonoverlapping intervals. Maintain separate wall time, review time and optimization time. Persist timestamps and use monotonic deltas during a running interval.
- **Assistance.** Keep one local model loaded with bounded context and queue. Treat page text as data. Validate output before display, including streamed chunks. A question, observation, concept, pseudocode and walkthrough are successive ceilings. Require explicit permission to end the independent attempt at level five. Preserve the maximum help actually shown.
- **Review and publishing.** Validate snapshot ID and line ranges. A durable job records status, retry count and result reference. Keep original code immutable. Build exports from explicit public fields and verify approval against the exact preview before writing. Handle remote divergence with a new preview.
- **Resource use.** Measure cold and warm latency, peak process memory and responsiveness during a realistic session on the 16 GB Mac. Begin with one JVM and one model. Introduce additional services only at their approved milestone.
