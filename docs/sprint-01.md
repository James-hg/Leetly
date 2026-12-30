# Sprint 1 proposal · Can Leetly follow a real practice session?

**Approved by the owner.** M0 feasibility. Ticket names below are local planning references. [Roadmap](roadmap.md) · [Design](design.md) · [Existing evidence](m0.md)

## Working agreement for every sprint

1. **Lead proposes.** Present a user-visible outcome, ticket scopes, dependencies, developer assignments, tests, demo, risks and decisions. Each sprint needs owner approval before issue creation or implementation. Revisit the plan for consequential design changes.
2. **Lead prepares GitHub.** Verify the repository, branch protection, remote changes, configured identity and available permissions. Create a sprint milestone and approved issues in James-hg/Leetly when available. Use public-safe summaries. Keep the handoff, personal history, private evidence and any credentials outside GitHub. Track agent ownership in issue text and on the local checklist. Use actual GitHub assignees only for real accounts.
3. **Two Terra developers work independently.** Each receives an issue, base SHA, dedicated worktree, feature branch, allowed files, dependencies and acceptance criteria. One active ticket per developer. The lead owns shared contracts and serializes edits to shared files. Blockers return to the lead. Developers may propose changes in the issue before expanding scope.
4. **Developers deliver.** Run relevant tests, inspect the staged diff and open one PR per issue with scope, evidence, manual reproduction, limitations, rollback and a closing reference to the actual issue. Each reports its PR URL, head SHA, checks and unresolved risks to the lead. Use the confirmed Git identity. If GitHub access fails, keep local commits and report the precise missing operation.
5. **Lead reviews and fixes.** Read the diff against acceptance criteria, verify failure paths, privacy and accessibility, rerun tests and inspect CI. Return substantial fixes to the author. Make small corrections directly on the ticket branch and rerun affected checks. Record review findings on the PR. Shared GitHub credentials can require an independent human reviewer under branch protection.
6. **Lead integrates.** Refresh against the latest base, resolve conflicts, retest combined behavior and merge passing PRs into the approved default branch. Verify the issue closed after merge. Keep incomplete tickets open with remaining evidence. A blocked check or required human review goes back to the owner.
7. **Lead reports and stops.** Send the demo, issue and PR links, actual test results, unresolved gaps and next sprint proposal. Update the checklist and decision records. Wait for explicit approval before beginning the next sprint.

Proposed workflow approval covers routine project issue creation, branch pushes, PRs, review fixes, merges and issue closure for approved tickets only. Separate approval applies to public learning content, repository visibility, billing, external data access and consequential architecture choices.

## Starting point and sequence

The initial local branch contains four setup commits through 7b4d49c. Two earlier offline experiments are uncommitted. Preserve both patches separately before creating worktrees. Verify remote state before opening the baseline PR. The two developers can prepare their individual branches from the reviewed baseline while it is in review. Merge the baseline first. Refresh each ticket branch against main before final checks.

### S1-01 · Establish the reviewed baseline — Lead

- **Scope** — Review the four existing setup commits, this approved plan, agent instructions, Gradle wrapper, SQLite test and CI. Inspect every tracked file for private content and machine-specific information. Split or redact local evidence before publishing.
- **Acceptance** — A clean checkout builds the extension, compiles Swift, passes Python host fixtures and runs Java 21 migration, reopen and duplicate-key tests. CI runs on the proposed merge. Confirm the private handoff and build artifacts are excluded.
- **Delivery** — One baseline issue and PR. Link the two following tickets to the baseline. Preserve the original working copy and both earlier experiments.

### S1-02 · Verify PWA signals — Terra A, pwa_dev

- **Scope** — Own the extension source and fixtures under probes/m0/extension. Review the earlier local patch. Keep permissions scoped to the approved origin. Show whether the route, focus, rendered editor and outcome label are available. Send only the fixed connectivity event to the probe host.
- **Acceptance** — Build with pnpm and run the Node fixtures. Test standalone gating, SPA navigation between two problems, focus loss, hidden and stale results, unknown labels, teardown and missing host. Compare a known long sample with rendered lines before and after scrolling. Treat incomplete source as requiring manual paste.
- **Live evidence** — Lead coordinates one Chrome session after the required installation confirmation. The owner controls Run and Submit. Record run-only, failed and accepted signals separately when available. A visible historical label cannot confirm a new submission. Report unsupported or unobserved cases precisely.
- **Delivery** — One issue and PR with a capability table, reproduction steps and a proposed fallback for each gap. Exclude raw source and account details.

### S1-03 · Verify island placement and focus — Terra B, macos_dev

- **Scope** — Own the Swift probe and native fixtures. Review the earlier safe-area patch. Exercise compact and expanded states without intercepting ordinary typing.
- **Acceptance** — Compile and run the self-test across negative monitor coordinates, a synthetic notch and a small display. On available hardware, inspect physical clearance, top-center placement, activation at launch and expansion, return of keyboard focus, Spaces and display changes. Record which screens were actually available.
- **Live evidence** — Lead coordinates the display session with the owner. Verify the delivered browser event triggers the panel. Record the startup focus discrepancy from the first run and test it again. Keep global shortcut registration out of this experiment.
- **Delivery** — One issue and PR with measurements, known limitations and instructions for repeating the test. A synthetic notch alone leaves the physical check open.

### S1-04 · Run the integrated demo and record the decision — Lead

- **Depends on** — S1-02 and S1-03 ready for joint testing. Use one integration checkout with both proposed changes. Coordinate all GUI work from one session.
- **Scope** — Connect the existing temporary host, add both offline suites to CI, test host errors and document the observed path. Verify the extension ID and exact allowed message. Record the Java transport as future work.
- **Demo** — Open the PWA → observe route and focus → trigger one local panel → navigate to another problem → check editor limits → distinguish observed signals → stop → verify removal of temporary host and extension and restoration of Chrome settings.
- **Acceptance** — Repeat the offline checks from a clean checkout. Document pass, fail or untested for each capability. Verify no code or result text was forwarded by the probe. Present supported automation and required manual steps to the owner. Keep blocked hardware or live checks visible and unresolved.
- **Delivery** — One integration PR with CI wiring, updated evidence and checklist. Recommend proceeding, narrowing to confirmed capabilities or repeating the experiment. Sprint 2 requires fresh approval.

## Exit conditions

The owner sees the actual integration path, its limits and a repeatable cleanup procedure. Every merged ticket has a reviewed diff, passing required checks and verified closure. Missing physical evidence or unavailable owner submissions remain explicit blockers for the corresponding tests. The next proposal addresses M0 packaging, pairing and model quality before M1 begins.
