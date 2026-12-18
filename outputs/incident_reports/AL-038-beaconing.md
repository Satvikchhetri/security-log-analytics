# AL-038 — Beaconing (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_075 contacted cdn-telemetry-03.example 47 times every ~15 min (interval CV 0.02).

| Field | Value |
|---|---|
| Alert | AL-038 |
| Detection | Beaconing |
| Severity | high |
| User | user_075 (Engineering, normally in Delhi, device LT-0075) |
| First seen | 2026-03-19 07:43:54 IST |
| Last seen | 2026-03-19 19:13:35 IST |
| Duration | 0 days 11:29:41 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | cdn-telemetry-03.example |
| Category | uncategorized |
| Requests | 47 |
| Median Interval Minutes | 15.0 |
| Interval Cv | 0.018 |
| Mean Bytes Out | 1000 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-19 07:43:54 | cdn-telemetry-03.example | POST | 1,025 | 683 | 200 |
| 2026-03-19 07:59:06 | cdn-telemetry-03.example | POST | 862 | 448 | 200 |
| 2026-03-19 08:13:58 | cdn-telemetry-03.example | POST | 861 | 496 | 200 |
| 2026-03-19 08:29:18 | cdn-telemetry-03.example | POST | 769 | 721 | 200 |
| 2026-03-19 08:44:07 | cdn-telemetry-03.example | POST | 1,236 | 856 | 200 |
| 2026-03-19 08:59:24 | cdn-telemetry-03.example | POST | 955 | 548 | 200 |
| 2026-03-19 09:14:10 | cdn-telemetry-03.example | POST | 1,173 | 638 | 200 |
| … | _36 further requests to the same domain_ | | | | |
| 2026-03-19 18:28:28 | cdn-telemetry-03.example | POST | 1,029 | 645 | 200 |
| 2026-03-19 18:43:47 | cdn-telemetry-03.example | POST | 1,287 | 793 | 200 |
| 2026-03-19 18:58:50 | cdn-telemetry-03.example | POST | 1,174 | 764 | 200 |
| 2026-03-19 19:13:35 | cdn-telemetry-03.example | POST | 1,253 | 550 | 200 |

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
