# AL-034 — Beaconing (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_281 contacted cdn-telemetry-08.example 31 times every ~20 min (interval CV 0.11).

| Field | Value |
|---|---|
| Alert | AL-034 |
| Detection | Beaconing |
| Severity | high |
| User | user_281 (Engineering, normally in Bengaluru, device LT-0281) |
| First seen | 2026-03-17 07:25:39 IST |
| Last seen | 2026-03-17 17:23:51 IST |
| Duration | 0 days 09:58:12 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | cdn-telemetry-08.example |
| Category | uncategorized |
| Requests | 31 |
| Median Interval Minutes | 20.1 |
| Interval Cv | 0.106 |
| Mean Bytes Out | 977 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-17 07:25:39 | cdn-telemetry-08.example | POST | 885 | 618 | 200 |
| 2026-03-17 07:47:06 | cdn-telemetry-08.example | POST | 1,165 | 694 | 200 |
| 2026-03-17 08:08:19 | cdn-telemetry-08.example | POST | 957 | 458 | 200 |
| 2026-03-17 08:28:16 | cdn-telemetry-08.example | POST | 800 | 715 | 200 |
| 2026-03-17 08:48:51 | cdn-telemetry-08.example | POST | 816 | 891 | 200 |
| 2026-03-17 09:10:32 | cdn-telemetry-08.example | POST | 1,010 | 873 | 200 |
| 2026-03-17 09:29:13 | cdn-telemetry-08.example | POST | 742 | 870 | 200 |
| … | _20 further requests to the same domain_ | | | | |
| 2026-03-17 16:29:05 | cdn-telemetry-08.example | POST | 800 | 568 | 200 |
| 2026-03-17 16:47:16 | cdn-telemetry-08.example | POST | 1,055 | 673 | 200 |
| 2026-03-17 17:05:05 | cdn-telemetry-08.example | POST | 1,235 | 478 | 200 |
| 2026-03-17 17:23:51 | cdn-telemetry-08.example | POST | 777 | 691 | 200 |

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
