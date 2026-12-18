# AL-071 — Beaconing (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_163 contacted cdn-telemetry-01.example 54 times every ~15 min (interval CV 0.02).

| Field | Value |
|---|---|
| Alert | AL-071 |
| Detection | Beaconing |
| Severity | high |
| User | user_163 (Support, normally in Bengaluru, device LT-0163) |
| First seen | 2026-04-06 07:23:31 IST |
| Last seen | 2026-04-06 20:37:28 IST |
| Duration | 0 days 13:13:57 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | cdn-telemetry-01.example |
| Category | uncategorized |
| Requests | 54 |
| Median Interval Minutes | 15.0 |
| Interval Cv | 0.018 |
| Mean Bytes Out | 973 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-04-06 07:23:31 | cdn-telemetry-01.example | POST | 835 | 564 | 200 |
| 2026-04-06 07:38:16 | cdn-telemetry-01.example | POST | 717 | 651 | 200 |
| 2026-04-06 07:53:32 | cdn-telemetry-01.example | POST | 840 | 587 | 200 |
| 2026-04-06 08:08:31 | cdn-telemetry-01.example | POST | 1,111 | 559 | 200 |
| 2026-04-06 08:23:55 | cdn-telemetry-01.example | POST | 948 | 643 | 200 |
| 2026-04-06 08:38:39 | cdn-telemetry-01.example | POST | 939 | 658 | 200 |
| 2026-04-06 08:53:30 | cdn-telemetry-01.example | POST | 962 | 672 | 200 |
| … | _43 further requests to the same domain_ | | | | |
| 2026-04-06 19:52:07 | cdn-telemetry-01.example | POST | 709 | 875 | 200 |
| 2026-04-06 20:07:05 | cdn-telemetry-01.example | POST | 1,161 | 519 | 200 |
| 2026-04-06 20:22:18 | cdn-telemetry-01.example | POST | 873 | 806 | 200 |
| 2026-04-06 20:37:28 | cdn-telemetry-01.example | POST | 816 | 467 | 200 |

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
