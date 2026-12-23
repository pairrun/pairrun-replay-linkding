<!-- pairrun -->
## pairrun · ✅ 24 passed

ℹ️ 1 pair left out: the CPU speed check just before it was more than 20% off this run's usual speed, so the machine was busy with something else.

ℹ️ LCP in "tags" fell with run order on base only (τ −0.55), not on PR: likely base's own behaviour, such as something that grows with each run.

ℹ️ FCP in "tags" fell with run order on base only (τ −0.55), not on PR: likely base's own behaviour, such as something that grows with each run.

ℹ️ TTFB in "bookmark" fell with run order on PR only (τ −0.55), not on base: likely PR's own behaviour, such as something that grows with each run.

ℹ️ Memory growth in "home" wasn't checked: loop 2 loaded a whole new page (a page.goto to another address, a reload, or a link the app doesn't handle itself), which frees the memory being measured.

<details><summary>24 passed · smallest change this run could catch</summary>

| | Flow · step | Metric | Change | Could catch |
|---|---|---|---|---|
| ✅ | home | LCP | +1% (+2 ms) (−3% … +5%) | 5.2% |
| ✅ | home | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | home | FCP | +1% (+2 ms) (−3% … +5%) | 10.0% |
| ✅ | home | TTFB | −2% (−1 ms) (−6% … +3%) | 10.0% |
| ✅ | home | Main-thread CPU | −2% (−2 ms) (−4% … ±0%) | 5.0% |
| ✅ | home | Server CPU | −4% (−1 ms) (−6% … −1%) | 10.0% |
| ✅ | home | Requests in all | 41, unchanged (every run) | any change in every run |
| ✅ | home | Queries in all | 15, unchanged (every run) | +5 queries or +20% in a step, in every run |
| ✅ | tags | LCP | −2% (−2 ms) (−5% … +2%) | 5.0% |
| ✅ | tags | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | tags | FCP | −2% (−2 ms) (−5% … +2%) | 10.0% |
| ✅ | tags | TTFB | +2% (±0 ms) (−4% … +7%) | 10.0% |
| ✅ | tags | Main-thread CPU | −2% (−1 ms) (−3% … ±0%) | 5.0% |
| ✅ | tags | Server CPU | +1% (±0 ms) (−2% … +3%) | 10.0% |
| ✅ | tags | Requests in all | 40, unchanged (every run) | any change in every run |
| ✅ | tags | Queries in all | 8, unchanged (every run) | +5 queries or +20% in a step, in every run |
| ✅ | bookmark | LCP | ±0% (+1 ms) (−2% … +3%) | 5.0% |
| ✅ | bookmark | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | bookmark | FCP | ±0% (+1 ms) (−2% … +3%) | 10.0% |
| ✅ | bookmark | TTFB | −1% (±0 ms) (−4% … +3%) | 10.0% |
| ✅ | bookmark | Main-thread CPU | ±0% (±0 ms) (−2% … +2%) | 5.0% |
| ✅ | bookmark | Server CPU | +1% (±0 ms) (−3% … +4%) | 10.0% |
| ✅ | bookmark | Requests in all | 40, unchanged (every run) | any change in every run |
| ✅ | bookmark | Queries in all | 16, unchanged (every run) | +5 queries or +20% in a step, in every run |
</details>

<details><summary>How this was measured</summary>

20 pairs (checked at 20: every blocking metric decided), alternating (base, PR, PR, base…) on one machine (GitHub-hosted, 4 vCPUs, AMD EPYC 9V45 96-Core Processor), one warm-up per side thrown away, fresh browser context every run. Browser: chromium 161.0.8219.4.
Base: `4e98a615c593123f961eb504a3c7729dd8844856` at merge base `4e98a61`; PR: `4e98a615c593123f961eb504a3c7729dd8844856` at `4e98a61`. Started with plain commands; the side not being measured was paused.
Server spans: SQLite queries from OpenTelemetry (the app's own OpenTelemetry).
Paired Wilcoxon + Hodges-Lehmann with a bootstrap interval; Holm-corrected for LCP and CLS, Benjamini-Hochberg for the rest.
Requests and errors are exact counts per flow step (each step waits until the network is quiet). A finding is reported only if it shows in every PR run and in no base run; a new error, in at least half of the PR runs and no base run.
The diagnostic runs also recorded CPU profiles (a sample every 250 µs, browser and Node server). A function counts as slower when both PR runs spent more time in it than both base runs, by at least 5 ms and 20%; it explains a CPU result but never decides one. Those runs record coverage too, which keeps V8 from optimizing, so a function's times there are larger than in the timed runs: compare base's with the PR's.
Database queries are counted per flow step from the server spans above (and from Postgres's statement log for a Postgres database); a query's shape is its text with the values stripped. The time after a count (`24× · 14 ms`) is how long those queries kept the page waiting: each query's own time plus the wait until the next one, up to 10 ms.
A query is slower when its time per execution is at least 50% longer over the pairs (the interval's lower end) and costs at least 2 ms more per run; that warns, and blocks when Postgres's plan for it has a new full scan.
Took 3 min 15 s · raw samples: `result.json in the pairrun-results artifact`
</details>
