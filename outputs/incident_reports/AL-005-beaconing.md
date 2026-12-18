# AL-005 — Beaconing (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_268 contacted cdn-update-00.example 49 times every ~10 min (interval CV 0.02).

| Field | Value |
|---|---|
| Alert | AL-005 |
| Detection | Beaconing |
| Severity | high |
| User | user_268 (Engineering, normally in Delhi, device LT-0268) |
| First seen | 2026-03-06 07:11:57 IST |
| Last seen | 2026-03-06 15:11:30 IST |
| Duration | 0 days 07:59:34 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | cdn-update-00.example |
| Category | uncategorized |
| Requests | 49 |
| Median Interval Minutes | 10.0 |
| Interval Cv | 0.017 |
| Mean Bytes Out | 986 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-06 07:11:57 | cdn-update-00.example | POST | 1,154 | 489 | 200 |
| 2026-03-06 07:21:51 | cdn-update-00.example | POST | 917 | 536 | 200 |
| 2026-03-06 07:31:46 | cdn-update-00.example | POST | 757 | 688 | 200 |
| 2026-03-06 07:42:04 | cdn-update-00.example | POST | 1,011 | 414 | 200 |
| 2026-03-06 07:51:53 | cdn-update-00.example | POST | 1,199 | 414 | 200 |
| 2026-03-06 08:02:03 | cdn-update-00.example | POST | 1,048 | 445 | 200 |
| 2026-03-06 08:11:56 | cdn-update-00.example | POST | 794 | 648 | 200 |
| … | _38 further requests to the same domain_ | | | | |
| 2026-03-06 14:41:35 | cdn-update-00.example | POST | 908 | 733 | 200 |
| 2026-03-06 14:51:27 | cdn-update-00.example | POST | 953 | 671 | 200 |
| 2026-03-06 15:01:36 | cdn-update-00.example | POST | 1,150 | 740 | 200 |
| 2026-03-06 15:11:30 | cdn-update-00.example | POST | 818 | 687 | 200 |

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
