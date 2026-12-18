# AL-041 — Beaconing (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_214 contacted cdn-metrics-04.example 56 times every ~15 min (interval CV 0.02).

| Field | Value |
|---|---|
| Alert | AL-041 |
| Detection | Beaconing |
| Severity | high |
| User | user_214 (Engineering, normally in Chennai, device LT-0214) |
| First seen | 2026-03-20 08:12:40 IST |
| Last seen | 2026-03-20 22:00:10 IST |
| Duration | 0 days 13:47:29 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | cdn-metrics-04.example |
| Category | uncategorized |
| Requests | 56 |
| Median Interval Minutes | 15.0 |
| Interval Cv | 0.017 |
| Mean Bytes Out | 1018 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-20 08:12:40 | cdn-metrics-04.example | POST | 1,096 | 563 | 200 |
| 2026-03-20 08:27:37 | cdn-metrics-04.example | POST | 1,246 | 620 | 200 |
| 2026-03-20 08:43:01 | cdn-metrics-04.example | POST | 1,279 | 542 | 200 |
| 2026-03-20 08:58:02 | cdn-metrics-04.example | POST | 783 | 813 | 200 |
| 2026-03-20 09:12:42 | cdn-metrics-04.example | POST | 820 | 468 | 200 |
| 2026-03-20 09:27:30 | cdn-metrics-04.example | POST | 1,074 | 835 | 200 |
| 2026-03-20 09:42:10 | cdn-metrics-04.example | POST | 1,153 | 890 | 200 |
| … | _45 further requests to the same domain_ | | | | |
| 2026-03-20 21:14:59 | cdn-metrics-04.example | POST | 1,179 | 711 | 200 |
| 2026-03-20 21:29:47 | cdn-metrics-04.example | POST | 1,159 | 804 | 200 |
| 2026-03-20 21:45:12 | cdn-metrics-04.example | POST | 1,196 | 579 | 200 |
| 2026-03-20 22:00:10 | cdn-metrics-04.example | POST | 1,153 | 757 | 200 |

## Innocent explanations to rule out first

- A newly rolled-out application's heartbeat or telemetry.
- Software update, backup or monitoring agent checking in.
- A browser tab left open on a dashboard that auto-refreshes.

## Triage checks

1. Who registered the domain, and how recently?
2. How many other hosts contact it? One host is far more interesting than two hundred.
3. Which process makes the request, and who signed it?
4. Do payload sizes vary in a way that suggests tasking?

## Recommended actions if it holds up

1. Isolate the host if the domain is uncategorised and unique to it; preserve memory before reimaging.
2. Block the domain at the proxy and hunt it across all users.
3. Pull the process tree and persistence mechanisms for the host.
4. If it's legitimate telemetry, allowlist the domain with the application owner recorded.

## Analyst disposition

- [ ] True positive — incident opened:
- [ ] Benign true positive — real activity, authorised:
- [ ] False positive — rule or data problem, tuning note:
- Analyst / date / time to triage:
