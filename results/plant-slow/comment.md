<!-- pairrun -->
## pairrun · ⛔ 2 regressions · ⚠️ 4 warnings · ✅ 18 passed

| | Flow · step | Metric | Base | PR | Change | Verdict |
|---|---|---|---|---|---|---|
| ⛔ | home | LCP | 146 ms | 236 ms | +67% (+98 ms) (+63% … +72%) | Regression |
| ⛔ | bookmark | LCP | 148 ms | 248 ms | +67% (+99 ms) (+63% … +70%) | Regression |
| ⚠️ | home | FCP | 146 ms | 236 ms | +67% (+98 ms) (+63% … +72%) | Slower |
| ⚠️ | home | TTFB | 26 ms | 125 ms | +386% (+99 ms) (+374% … +397%) | Slower |
| ⚠️ | bookmark | FCP | 148 ms | 248 ms | +67% (+99 ms) (+63% … +70%) | Slower |
| ⚠️ | bookmark | TTFB | 25 ms | 123 ms | +395% (+98 ms) (+380% … +405%) | Slower |

📍 **home** · LCP +67% (+98 ms) (+63% … +72%), FCP, TTFB → `bookmarks/views/bookmarks.py:44` *(in your diff)*, near line 42
📍 **bookmark** · LCP +67% (+99 ms) (+63% … +70%), FCP, TTFB → `bookmarks/views/bookmarks.py:44` *(in your diff)*, near line 42

🖼️ **home:** LCP element `div#tag-cloud-container > div.tag-cloud > div.unselected-tags > p.group` (the same on base)

🖼️ **bookmark:** LCP element `div#tag-cloud-container > div.tag-cloud > div.unselected-tags > p.group` (the same on base)

🐢 **home** · slower on the server: `GET /bookmarks` (`index`, `bookmarks/views/bookmarks.py:42`) 19 ms → 118 ms

🐢 **bookmark** · slower on the server: `GET /bookmarks` (`index`, `bookmarks/views/bookmarks.py:42`) 23 ms → 121 ms

ℹ️ Memory growth in "home" wasn't checked: loop 2 loaded a whole new page (a page.goto to another address, a reload, or a link the app doesn't handle itself), which frees the memory being measured.

<details><summary>18 passed · smallest change this run could catch</summary>

| | Flow · step | Metric | Change | Could catch |
|---|---|---|---|---|
| ✅ | home | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | home | Main-thread CPU | −1% (−1 ms) (−2% … +1%) | 5.0% |
| ✅ | home | Server CPU | +1% (+1 ms) (−1% … +4%) | 10.0% |
| ✅ | home | Requests in all | 41, unchanged (every run) | any change in every run |
| ✅ | home | Queries in all | 15, unchanged (every run) | +5 queries or +20% in a step, in every run |
| ✅ | tags | LCP | +1% (+2 ms) (−2% … +5%) | 5.2% |
| ✅ | tags | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | tags | FCP | +1% (+2 ms) (−2% … +5%) | 10.0% |
| ✅ | tags | TTFB | +2% (±0 ms) (−2% … +6%) | 10.0% |
| ✅ | tags | Main-thread CPU | −1% (−1 ms) (−3% … +1%) | 5.0% |
| ✅ | tags | Server CPU | +2% (±0 ms) (−1% … +6%) | 10.0% |
| ✅ | tags | Requests in all | 40, unchanged (every run) | any change in every run |
| ✅ | tags | Queries in all | 8, unchanged (every run) | +5 queries or +20% in a step, in every run |
| ✅ | bookmark | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | bookmark | Main-thread CPU | ±0% (±0 ms) (−1% … +2%) | 5.0% |
| ✅ | bookmark | Server CPU | −2% (−1 ms) (−4% … +1%) | 10.0% |
| ✅ | bookmark | Requests in all | 40, unchanged (every run) | any change in every run |
| ✅ | bookmark | Queries in all | 16, unchanged (every run) | +5 queries or +20% in a step, in every run |
</details>

<details><summary>Screenshots of the slower flows</summary>

In the results folder, next to result.json:

- home · open: base `diagnostics/home-base-126.step-1.png`, PR `diagnostics/home-pr-127.step-1.png`
- bookmark · open: base `diagnostics/bookmark-base-134.step-1.png`, PR `diagnostics/bookmark-pr-135.step-1.png`
</details>

<details><summary>How this was measured</summary>

20 pairs (checked at 20: every blocking metric decided), alternating (base, PR, PR, base…) on one machine (GitHub-hosted, 4 vCPUs, AMD EPYC 9V74 80-Core Processor), one warm-up per side thrown away, fresh browser context every run. Browser: chromium 161.0.8219.4.
All flows ran: there's no flow coverage for this merge base yet (the warm workflow on the default branch records it).
Base: `4e98a615c593123f961eb504a3c7729dd8844856` at merge base `4e98a61`; PR: `d4c32493245e0b175ec3d09367d3170913fdd39c` at `d4c3249`. Started with plain commands; the side not being measured was paused.
Server spans: SQLite queries from OpenTelemetry (the app's own OpenTelemetry).
Paired Wilcoxon + Hodges-Lehmann with a bootstrap interval; Holm-corrected for LCP and CLS, Benjamini-Hochberg for the rest.
Requests and errors are exact counts per flow step (each step waits until the network is quiet). A finding is reported only if it shows in every PR run and in no base run; a new error, in at least half of the PR runs and no base run.
The diagnostic runs also recorded CPU profiles (a sample every 250 µs, browser and Node server). A function counts as slower when both PR runs spent more time in it than both base runs, by at least 5 ms and 20%; it explains a CPU result but never decides one. Those runs record coverage too, which keeps V8 from optimizing, so a function's times there are larger than in the timed runs: compare base's with the PR's.
Database queries are counted per flow step from the server spans above (and from Postgres's statement log for a Postgres database); a query's shape is its text with the values stripped. The time after a count (`24× · 14 ms`) is how long those queries kept the page waiting: each query's own time plus the wait until the next one, up to 10 ms.
A query is slower when its time per execution is at least 50% longer over the pairs (the interval's lower end) and costs at least 2 ms more per run; that warns, and blocks when Postgres's plan for it has a new full scan.
Took 3 min 29 s · raw samples: `result.json in the pairrun-results artifact`
</details>
