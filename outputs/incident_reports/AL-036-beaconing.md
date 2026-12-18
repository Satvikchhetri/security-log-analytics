# AL-036 — Beaconing (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_021 contacted cdn-sync-05.example 28 times every ~19 min (interval CV 0.13).

| Field | Value |
|---|---|
| Alert | AL-036 |
| Detection | Beaconing |
| Severity | high |
| User | user_021 (Finance, normally in Kolkata, device LT-0021) |
| First seen | 2026-03-18 07:42:38 IST |
| Last seen | 2026-03-18 16:36:42 IST |
| Duration | 0 days 08:54:04 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | cdn-sync-05.example |
| Category | uncategorized |
| Requests | 28 |
| Median Interval Minutes | 18.6 |
| Interval Cv | 0.126 |
| Mean Bytes Out | 1004 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-18 07:42:38 | cdn-sync-05.example | POST | 920 | 438 | 200 |
| 2026-03-18 08:01:01 | cdn-sync-05.example | POST | 772 | 681 | 200 |
| 2026-03-18 08:18:52 | cdn-sync-05.example | POST | 1,249 | 454 | 200 |
| 2026-03-18 08:35:21 | cdn-sync-05.example | POST | 933 | 892 | 200 |
| 2026-03-18 08:53:17 | cdn-sync-05.example | POST | 917 | 445 | 200 |
| 2026-03-18 09:10:04 | cdn-sync-05.example | POST | 965 | 613 | 200 |
| 2026-03-18 09:32:45 | cdn-sync-05.example | POST | 1,108 | 853 | 200 |
| … | _17 further requests to the same domain_ | | | | |
| 2026-03-18 15:40:07 | cdn-sync-05.example | POST | 1,210 | 567 | 200 |
| 2026-03-18 15:58:21 | cdn-sync-05.example | POST | 1,013 | 726 | 200 |
| 2026-03-18 16:15:07 | cdn-sync-05.example | POST | 921 | 495 | 200 |
| 2026-03-18 16:36:42 | cdn-sync-05.example | POST | 1,051 | 662 | 200 |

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
