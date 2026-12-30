# Sprint 2 · Local feasibility

The owner preapproved this round. The lead reviews and merges verified work. The remaining real editor and Spaces checks stay with [#2](https://github.com/James-hg/Leetly/issues/2) and [#3](https://github.com/James-hg/Leetly/issues/3). The installed PWA required minimal-ui detection. Treat a failed native reply as disconnected and require manual confirmation for uncertain results.

| Ticket | Scope | Acceptance |
|---|---|---|
| [#11](https://github.com/James-hg/Leetly/issues/11) · Terra A | Java 21 packaging and SQLite | Launch a real jar on loopback, validate a temporary credential, reject missing and invalid credentials, reopen migrated data |
| [#12](https://github.com/James-hg/Leetly/issues/12) · Terra B | Browser dashboard compatibility | Pin the web stack, produce a production build and serve synthetic content on loopback |
| [#13](https://github.com/James-hg/Leetly/issues/13) · Lead | Local tutor benchmark | Measure cold and warm original prompts, reject malformed or echoed questions, inspect pedagogical quality |

## Level 1 benchmark

Run `python3 probes/m0/benchmark.py` with an idle local Ollama and qwen3:4b installed. Only the final variant is retained. The script checks basic structure. Read the actual wording before drawing conclusions about usefulness.

All three synthetic scenarios used temperature zero, disabled thinking and a 2,048-token context. With a 96-token limit two replies were incomplete and the third failed basic screening. With a shorter wording instruction and a 192-token cap all three failed screening. Providing one original example at the same 192-token cap produced three structurally valid questions. Ollama reported 2,865,674,321 allocated bytes. These single observations include other development work running on the Mac.

| Scenario | First content | Complete | Review |
|---|---:|---:|---|
| Chronological readings, cold | 9.067 s | 9.598 s | Restated the goal and missed the repeated comparisons |
| Repeat visitors, warm | 0.131 s | 0.756 s | Implied a failure in a working but inefficient scan |
| Adjacent readings, warm | 0.119 s | 0.676 s | Directed attention to the index at the failing boundary |

Keep the model experimental. The first streamed content can be JSON syntax. Show only a validated question. Before live tutoring, test more unseen scenarios, reject misleading assumptions, enforce hint ceilings and provide a safe fallback.

## Proposed integration decision

The browser should use same-origin requests to the Next.js server. Only trusted local processes should use the backend credential. Prototype a short-lived, single-use pairing code issued by the native app, a server-side exchange and an HttpOnly session with origin and CSRF checks. Test expired, replayed and cross-origin requests, restart and revocation. Keep the installation secret in Keychain and code capture on demand. Default to discarding temporary context at session end. Require explicit confirmation before retaining a submitted snapshot. These production choices need owner review.

## Next round

Finish the live evidence and the browser pairing prototype before opening M1. Coordinate one owner-driven practice session with a long editor, a run and any naturally occurring outcomes. Verify focus transitions and Spaces. Test browser pairing against the packaged service with negative cases, then review the retention policy. The first M1 slice can then connect Today to a manual elapsed-time session with pause and restart.

## Integration evidence

The Java 21 jar passed the packaged probe test for missing and incorrect tokens, an Origin header, denied paths and methods, a valid local request, and SQLite persistence across restart. [Backend PR](https://github.com/James-hg/Leetly/pull/16)

The Next.js 16.5.3 production build served synthetic text on IPv4 loopback. Chrome displayed the expected heading and sample session. The test server was stopped afterward. [Dashboard PR](https://github.com/James-hg/Leetly/pull/15)

The two probes run independently. A browser session connected to private practice data still requires a reviewed pairing mechanism.
