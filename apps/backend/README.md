# Temporary backend packaging probe

This M0 spike starts an executable Spring Boot jar on a randomly assigned loopback port. `GET /api/v1/probe` accepts a caller-supplied, short-lived random token in the `X-Leetly-Probe-Token` header. Requests with an Origin header are rejected; all other paths and methods are denied. This is a feasibility experiment, not production pairing, token distribution, or an application API. Environment variables are not a secure long-term token custody mechanism. Do not use real credentials or practice data.

From this directory, run `./gradlew test bootJar` and `python3 src/test/probe/packaged_probe_test.py`. The latter starts the jar with a synthetic random token and temporary SQLite database, checks access and rejection, restarts it, verifies a synthetic row and removes temporary data. It requires permission to bind a loopback socket. The existing migration test separately checks duplicate IDs.

Production installation identity, token lifecycle, origin policy and authenticated real-time events remain open decisions. The probe does not establish secure pairing with the extension, dashboard or island.
