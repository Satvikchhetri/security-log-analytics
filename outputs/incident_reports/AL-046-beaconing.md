# AL-046 — Beaconing (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_155 contacted cdn-sync-02.example 29 times every ~10 min (interval CV 0.02).

| Field | Value |
|---|---|
| Alert | AL-046 |
| Detection | Beaconing |
| Severity | high |
| User | user_155 (Engineering, normally in Mumbai, device LT-0155) |
| First seen | 2026-03-23 08:48:21 IST |
| Last seen | 2026-03-23 13:28:11 IST |
| Duration | 0 days 04:39:49 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | cdn-sync-02.example |
| Category | uncategorized |
| Requests | 29 |
| Median Interval Minutes | 10.0 |
| Interval Cv | 0.02 |
| Mean Bytes Out | 990 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-23 08:48:21 | cdn-sync-02.example | POST | 878 | 624 | 200 |
| 2026-03-23 08:58:07 | cdn-sync-02.example | POST | 832 | 521 | 200 |
| 2026-03-23 09:08:19 | cdn-sync-02.example | POST | 1,078 | 818 | 200 |
| 2026-03-23 09:18:34 | cdn-sync-02.example | POST | 1,163 | 688 | 200 |
| 2026-03-23 09:28:42 | cdn-sync-02.example | POST | 720 | 578 | 200 |
| 2026-03-23 09:38:27 | cdn-sync-02.example | POST | 1,241 | 516 | 200 |
| 2026-03-23 09:48:31 | cdn-sync-02.example | POST | 883 | 737 | 200 |
| … | _18 further requests to the same domain_ | | | | |
| 2026-03-23 12:58:43 | cdn-sync-02.example | POST | 1,099 | 428 | 200 |
| 2026-03-23 13:08:43 | cdn-sync-02.example | POST | 1,050 | 454 | 200 |
| 2026-03-23 13:18:28 | cdn-sync-02.example | POST | 900 | 844 | 200 |
| 2026-03-23 13:28:11 | cdn-sync-02.example | POST | 850 | 639 | 200 |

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
