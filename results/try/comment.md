<!-- pairrun -->
## pairrun (quick) · ❔ 1 inconclusive · ✅ 4 passed

**Quick mode: counts only, timing not measured.** Requests, errors and database queries were counted; page speed needs a full run.

| | Flow · step | Metric | Base | PR | Change | Verdict |
|---|---|---|---|---|---|---|
| ❔ | tags | Flow | 0 of 1 runs failed | 1 of 2 runs failed | `expect(locator).toBeVisible() failed · Locator: getByText('tag01').first() · Expected: visible · Timeout: 5000ms · Error: element(s) not found`<br>screenshot: `/home/runner/work/_temp/pairrun-results/compare-2026-12-23T12-21-29-692-568feb97/failures/tags-pr-16.png` | Flaky flow |

<details><summary>4 passed · smallest change this run could catch</summary>

| | Flow · step | Metric | Change | Could catch |
|---|---|---|---|---|
| ✅ | home | Requests in all | 41 → 41–47, varies between runs | any change in every run |
| ✅ | home | Queries in all | 13–15 → 15–29, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | bookmark | Requests in all | 40 → 40–43, varies between runs | any change in every run |
| ✅ | bookmark | Queries in all | 16 → 16–26, varies between runs | +5 queries or +20% in a step, in every run |
</details>

<details><summary>How this was measured</summary>

3 runs per side, alternating (base, PR, PR, base…) on one machine (GitHub-hosted, 4 vCPUs, INTEL(R) XEON(R) PLATINUM 8573C), one warm-up per side thrown away, fresh browser context every run. Browser: chromium 161.0.8219.4.
Base: `caaa3cb5cf66dca197235181e51d8cccbf413707` at merge base `caaa3cb`; PR: `caaa3cb5cf66dca197235181e51d8cccbf413707` at `caaa3cb`. Started with plain commands; the side not being measured was paused.
Server spans: SQLite queries from OpenTelemetry (the app's own OpenTelemetry).
Requests and errors are exact counts per flow step (each step waits until the network is quiet). A finding is reported only if it shows in every PR run and in no base run; a new error, in at least half of the PR runs and no base run.
Database queries are counted per flow step from the server spans above (and from Postgres's statement log for a Postgres database); a query's shape is its text with the values stripped. The time after a count (`24× · 14 ms`) is how long those queries kept the page waiting: each query's own time plus the wait until the next one, up to 10 ms.
Took 1 min 22 s · raw samples: `result.json in the pairrun-results artifact`
</details>
