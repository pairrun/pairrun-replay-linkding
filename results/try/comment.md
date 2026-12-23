<!-- pairrun -->
## pairrun (quick) · ✅ 6 passed

**Quick mode: counts only, timing not measured.** Requests, errors and database queries were counted; page speed needs a full run.

<details><summary>6 passed · smallest change this run could catch</summary>

| | Flow · step | Metric | Change | Could catch |
|---|---|---|---|---|
| ✅ | home | Requests in all | 41, unchanged (every run) | any change in every run |
| ✅ | home | Queries in all | 15, unchanged (every run) | +5 queries or +20% in a step, in every run |
| ✅ | tags | Requests in all | 40, unchanged (every run) | any change in every run |
| ✅ | tags | Queries in all | 8, unchanged (every run) | +5 queries or +20% in a step, in every run |
| ✅ | bookmark | Requests in all | 40, unchanged (every run) | any change in every run |
| ✅ | bookmark | Queries in all | 16, unchanged (every run) | +5 queries or +20% in a step, in every run |
</details>

<details><summary>How this was measured</summary>

3 runs per side, alternating (base, PR, PR, base…) on one machine (GitHub-hosted, 4 vCPUs, INTEL(R) XEON(R) PLATINUM 8573C), one warm-up per side thrown away, fresh browser context every run. Browser: chromium 161.0.8219.4.
Base: `4e98a615c593123f961eb504a3c7729dd8844856` at merge base `4e98a61`; PR: `4e98a615c593123f961eb504a3c7729dd8844856` at `4e98a61`. Started with plain commands; the side not being measured was paused.
Server spans: SQLite queries from OpenTelemetry (the app's own OpenTelemetry).
Requests and errors are exact counts per flow step (each step waits until the network is quiet). A finding is reported only if it shows in every PR run and in no base run; a new error, in at least half of the PR runs and no base run.
Database queries are counted per flow step from the server spans above (and from Postgres's statement log for a Postgres database); a query's shape is its text with the values stripped. The time after a count (`24× · 14 ms`) is how long those queries kept the page waiting: each query's own time plus the wait until the next one, up to 10 ms.
Took 1 min 10 s · raw samples: `result.json in the pairrun-results artifact`
</details>
