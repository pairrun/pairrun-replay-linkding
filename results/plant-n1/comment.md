<!-- pairrun -->
## pairrun · ⛔ 3 regressions · ⚠️ 7 warnings · ❔ 1 inconclusive · ✅ 15 passed

| | Flow · step | Metric | Base | PR | Change | Verdict |
|---|---|---|---|---|---|---|
| ⛔ | home | LCP | 148 ms | 164 ms | +12% (+18 ms) (+11% … +15%) | Regression |
| ⛔ | bookmark | LCP | 150 ms | 164 ms | +11% (+16 ms) (+9% … +13%) | Regression |
| ⛔ | home · open | Database | 0× | 60× · 21 ms | `select "bookmarks_tag"."id", "bookmarks_tag"."name", "bookmarks_tag"."date_added", "bookmarks_tag"."owner_id" from "b … okmarks_bookmark_tags"."bookmark_id" = ?` · during `GET /bookmarks` | N+1 queries (SQLite) |
| ⚠️ | home | FCP | 148 ms | 164 ms | +12% (+18 ms) (+11% … +15%) | Slower |
| ⚠️ | home | TTFB | 27 ms | 43 ms | +64% (+17 ms) (+60% … +69%) | Slower |
| ⚠️ | home | Server CPU | 40 ms | 58 ms | +48% (+19 ms) (+43% … +52%) | Slower |
| ⚠️ | bookmark | FCP | 150 ms | 164 ms | +11% (+16 ms) (+9% … +13%) | Slower |
| ⚠️ | bookmark | TTFB | 25 ms | 42 ms | +70% (+17 ms) (+65% … +75%) | Slower |
| ⚠️ | bookmark | Server CPU | 39 ms | 57 ms | +48% (+19 ms) (+45% … +52%) | Slower |
| ⚠️ | bookmark · open | Database | 16× · 21 ms | 75× · 38 ms | +59 queries · during `GET /bookmarks` | More queries |

…and 1 more in the raw results.

📍 **home · open** · N+1 queries (SQLite) `select "bookmarks_tag"."id", "bookmarks_tag"."name", "bookmarks_tag"."date_added", "bookmarks_tag"."owner_id" from "bookmarks_tag" inner join "bookmarks_bookma…` → `bookmarks/views/contexts.py:214` *(called from your diff)*, seen at line 217
📍 **bookmark · open** · More queries → `bookmarks/views/contexts.py:214` *(called from your diff)*, seen at line 217

🖼️ **home:** LCP element `div#tag-cloud-container > div.tag-cloud > div.unselected-tags > p.group` (the same on base)

🖼️ **bookmark:** LCP element `div#tag-cloud-container > div.tag-cloud > div.unselected-tags > p.group` (the same on base)

🐢 **home** · slower on the server: `GET /bookmarks` (`index`, `bookmarks/views/bookmarks.py:42`) 19 ms → 36 ms

🐢 **bookmark** · slower on the server: `GET /bookmarks` (`index`, `bookmarks/views/bookmarks.py:42`) 22 ms → 40 ms

🔗 **home · open:** LCP +18 ms; this step's database queries took 17 ms longer (60 more queries).

🔗 **bookmark · open:** LCP +16 ms; this step's database queries took 17 ms longer (59 more queries).

ℹ️ Memory growth in "home" wasn't checked: loop 2 loaded a whole new page (a page.goto to another address, a reload, or a link the app doesn't handle itself), which frees the memory being measured.

<details><summary>15 passed · smallest change this run could catch</summary>

| | Flow · step | Metric | Change | Could catch |
|---|---|---|---|---|
| ✅ | home | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | home | Main-thread CPU | +1% (+1 ms) (−2% … +4%) | 5.0% |
| ✅ | home | Requests in all | 41, unchanged (every run) | any change in every run |
| ✅ | home | Queries in all | 15 → 74 (see the table above) | +5 queries or +20% in a step, in every run |
| ✅ | tags | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | tags | FCP | +2% (+2 ms) (−2% … +5%) | 10.0% |
| ✅ | tags | TTFB | +3% (±0 ms) (−3% … +8%) | 10.0% |
| ✅ | tags | Main-thread CPU | ±0% (±0 ms) (−2% … +2%) | 5.0% |
| ✅ | tags | Server CPU | ±0% (±0 ms) (−3% … +3%) | 10.0% |
| ✅ | tags | Requests in all | 40, unchanged (every run) | any change in every run |
| ✅ | tags | Queries in all | 8, unchanged (every run) | +5 queries or +20% in a step, in every run |
| ✅ | bookmark | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | bookmark | Main-thread CPU | ±0% (±0 ms) (−2% … +2%) | 5.0% |
| ✅ | bookmark | Requests in all | 40, unchanged (every run) | any change in every run |
| ✅ | bookmark | Queries in all | 16 → 75 (see the table above) | +5 queries or +20% in a step, in every run |
</details>

<details><summary>Screenshots of the slower flows</summary>

In the results folder, next to result.json:

- home · open: base `diagnostics/home-base-126.step-1.png`, PR `diagnostics/home-pr-127.step-1.png`
- bookmark · open: base `diagnostics/bookmark-base-134.step-1.png`, PR `diagnostics/bookmark-pr-135.step-1.png`
</details>

<details><summary>How this was measured</summary>

20 pairs (checked at 20: a blocking regression found, so more pairs could only add detail), alternating (base, PR, PR, base…) on one machine (GitHub-hosted, 4 vCPUs, AMD EPYC 9V74 80-Core Processor), one warm-up per side thrown away, fresh browser context every run. Browser: chromium 161.0.8219.4.
All flows ran: there's no flow coverage for this merge base yet (the warm workflow on the default branch records it).
Base: `4e98a615c593123f961eb504a3c7729dd8844856` at merge base `4e98a61`; PR: `47752e885a542c8399447bc080d787eca30bdbd7` at `47752e8`. Started with plain commands; the side not being measured was paused.
Server spans: SQLite queries from OpenTelemetry (the app's own OpenTelemetry).
Paired Wilcoxon + Hodges-Lehmann with a bootstrap interval; Holm-corrected for LCP and CLS, Benjamini-Hochberg for the rest.
Requests and errors are exact counts per flow step (each step waits until the network is quiet). A finding is reported only if it shows in every PR run and in no base run; a new error, in at least half of the PR runs and no base run.
The diagnostic runs also recorded CPU profiles (a sample every 250 µs, browser and Node server). A function counts as slower when both PR runs spent more time in it than both base runs, by at least 5 ms and 20%; it explains a CPU result but never decides one. Those runs record coverage too, which keeps V8 from optimizing, so a function's times there are larger than in the timed runs: compare base's with the PR's.
Database queries are counted per flow step from the server spans above (and from Postgres's statement log for a Postgres database); a query's shape is its text with the values stripped. The time after a count (`24× · 14 ms`) is how long those queries kept the page waiting: each query's own time plus the wait until the next one, up to 10 ms.
A query is slower when its time per execution is at least 50% longer over the pairs (the interval's lower end) and costs at least 2 ms more per run; that warns, and blocks when Postgres's plan for it has a new full scan.
Took 3 min 28 s · raw samples: `result.json in the pairrun-results artifact`
</details>
