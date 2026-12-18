# AL-020 — Beaconing (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_134 contacted cdn-sync-06.example 26 times every ~14 min (interval CV 0.10).

| Field | Value |
|---|---|
| Alert | AL-020 |
| Detection | Beaconing |
| Severity | high |
| User | user_134 (Finance, normally in Bengaluru, device LT-0134) |
| First seen | 2026-03-11 08:14:21 IST |
| Last seen | 2026-03-11 14:15:41 IST |
| Duration | 0 days 06:01:20 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | cdn-sync-06.example |
| Category | uncategorized |
| Requests | 26 |
| Median Interval Minutes | 14.3 |
| Interval Cv | 0.1 |
| Mean Bytes Out | 983 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-11 08:14:21 | cdn-sync-06.example | POST | 1,257 | 628 | 200 |
| 2026-03-11 08:27:28 | cdn-sync-06.example | POST | 993 | 738 | 200 |
| 2026-03-11 08:41:02 | cdn-sync-06.example | POST | 1,200 | 681 | 200 |
| 2026-03-11 08:53:51 | cdn-sync-06.example | POST | 1,140 | 591 | 200 |
| 2026-03-11 09:08:57 | cdn-sync-06.example | POST | 835 | 669 | 200 |
| 2026-03-11 09:24:08 | cdn-sync-06.example | POST | 759 | 805 | 200 |
| 2026-03-11 09:39:43 | cdn-sync-06.example | POST | 773 | 690 | 200 |
| … | _15 further requests to the same domain_ | | | | |
| 2026-03-11 13:29:55 | cdn-sync-06.example | POST | 1,052 | 699 | 200 |
| 2026-03-11 13:45:45 | cdn-sync-06.example | POST | 991 | 584 | 200 |
| 2026-03-11 14:00:14 | cdn-sync-06.example | POST | 1,151 | 863 | 200 |
| 2026-03-11 14:15:41 | cdn-sync-06.example | POST | 1,132 | 498 | 200 |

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
