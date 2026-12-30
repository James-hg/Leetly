# Local dashboard compatibility spike

From the repository root, with Node 22 and pnpm 9.0.6:

```sh
pnpm install --frozen-lockfile
pnpm --filter @leetly/desktop-dashboard build
pnpm --filter @leetly/desktop-dashboard start
```

Open `http://127.0.0.1:3210/` in a browser, then stop the server with Ctrl-C. The page contains synthetic text only. `start` explicitly binds to IPv4 loopback; this spike does not launch a browser itself. A terminal HTTP request can check the page without opening a browser.

This is not a private-data dashboard: loopback is not authentication, and other local processes or browser contexts may still access it. Before real data or state-changing endpoints, decide and review per-installation pairing, session authentication, origin checks and CSRF protections. Do not place installation secrets in URLs, logs or browser bundles. No pairing mechanism or production security decision is implemented here.
