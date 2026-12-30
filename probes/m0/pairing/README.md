# Disposable local browser pairing probe

This synthetic experiment connects a browser page to the existing packaged Java connectivity probe through a separate loopback-only Python server. It does not use the Next.js dashboard, the native app, the extension, LeetCode content, or real practice data. It is not a production architecture decision.

The server displays a random, single-use code locally, valid for two minutes. Successful exchange creates an in-memory five-minute session. The browser receives an HttpOnly, SameSite=Strict local session cookie and a separate CSRF value held only in page memory. Each state-changing request requires the exact loopback Host and Origin; authenticated requests also require the CSRF value. The Java token remains on the server and the backend receives a fixed connectivity request only. Disconnect revokes the session. Stopping or restarting the server destroys the code and all sessions.

This uses only an isolated first-party local cookie, never LeetCode or account cookies. Loopback HTTP is used for this experiment, so the cookie is not marked Secure. Cookies are scoped by host rather than port, and another service on 127.0.0.1 may receive the cookie: use a disposable browser profile and no unrelated local services. Reload loses the page's in-memory CSRF value; stop and restart the pairing server for a new code. Do not interpret a closed tab as revocation; use Disconnect or stop the server. Concurrent requests already in flight when Disconnect occurs may finish. Local processes and browser extensions are outside this probe's trust boundary. Environment variables and terminal output are not suitable long-term credential custody. Production identity, lifecycle, origin isolation, native issuance and Keychain integration remain open for owner review.

## Repeat with synthetic values

1. From the repository root, build the backend with `apps/backend/gradlew -p apps/backend test bootJar`.
2. Run `python3 -m unittest discover -s probes/m0/pairing -v` for HTTP checks. Run `python3 probes/m0/pairing/packaged_test.py` for an automated connection to the packaged Java jar and revocation. Both need loopback socket access and use temporary synthetic values.
3. For a manual browser check, create a temporary random token and database outside the repository, launch the jar with `LEETLY_PROBE_TOKEN` and `LEETLY_PROBE_DB_URL` as described in `apps/backend/README.md`, then launch `python3 probes/m0/pairing/server.py --backend-port PORT` with the same token in its environment. Use the actual port printed by Java. Open the printed URL in a disposable browser profile, enter the printed code, select **Check Java probe**, then **Disconnect**. Stop both processes and delete temporary data.

The automated checks exercise expiry, single use, origin and CSRF requirements, session expiry, restart, disconnect and unavailable backend. They do not prove security against all local software or establish behavior in the actual dashboard or PWA. The real Chrome PWA integration, installation identity and production permission model remain unverified.

## Observed browser check

A separate Chrome check with an isolated temporary profile paired, observed the HttpOnly cookie, reached the packaged Java 21 probe, then disconnected and observed the cookie removed. This was a synthetic local check, not a test of the actual dashboard or LeetCode PWA.
