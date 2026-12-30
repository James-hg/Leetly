# 0001 · Open the private dashboard in the default browser

Accepted for M1 under owner delegation. Leetly will open a local Next.js dashboard from the menu bar. The island remains native and works with the dashboard closed.

This avoids a second WebKit integration and lets us exercise the same interface with Playwright. A browser shares its environment with other sites and extensions. Bind to loopback, restrict origins, check CSRF, authenticate sessions and keep the installation secret out of URLs, logs and browser bundles. Review the initial pairing flow before implementation. Reconsider WKWebView if browser isolation or window management becomes a problem.
