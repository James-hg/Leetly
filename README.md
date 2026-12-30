# Leetly
My personal Duolingo for LeetCode — building better problem-solving skills, one challenge, one streak, and one lesson at a time.

## Development

Leetly is in [M0 feasibility testing](docs/m0.md). The [milestone checklist](MASTER-CHECKLIST.md) tracks what has been verified. No daily practice app is available yet.

Use Node 22, pnpm 9.0.6, Python 3 and a Gradle-compatible JDK. Gradle provisions Java 21 if missing. Swift compilation requires macOS with Xcode tools.

```sh
pnpm install --frozen-lockfile --ignore-scripts
pnpm --filter m0-probe build
python3 -m unittest discover -s probes/m0
apps/backend/gradlew -p apps/backend test
swiftc probes/m0/island.swift -o "$TMPDIR/leetly-panel"
```

These checks do not install the Chrome probe or start monitoring.
