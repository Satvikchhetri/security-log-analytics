# AL-047 — Beaconing (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_024 contacted heartbeat.collabapp.example 27 times every ~15 min (interval CV 0.02).

| Field | Value |
|---|---|
| Alert | AL-047 |
| Detection | Beaconing |
| Severity | medium |
| User | user_024 (IT, normally in Delhi, device LT-0024) |
| First seen | 2026-03-23 09:00:00 IST |
| Last seen | 2026-03-23 15:28:55 IST |
| Duration | 0 days 06:28:56 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | heartbeat.collabapp.example |
| Category | collaboration |
| Requests | 27 |
| Median Interval Minutes | 15.0 |
| Interval Cv | 0.017 |
| Mean Bytes Out | 513 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-23 09:00:00 | heartbeat.collabapp.example | POST | 714 | 605 | 200 |
| 2026-03-23 09:14:46 | heartbeat.collabapp.example | POST | 416 | 315 | 200 |
| 2026-03-23 09:30:09 | heartbeat.collabapp.example | POST | 452 | 523 | 200 |
| 2026-03-23 09:45:16 | heartbeat.collabapp.example | POST | 554 | 385 | 200 |
| 2026-03-23 10:00:22 | heartbeat.collabapp.example | POST | 752 | 628 | 200 |
| 2026-03-23 10:14:58 | heartbeat.collabapp.example | POST | 500 | 386 | 200 |
| 2026-03-23 10:29:33 | heartbeat.collabapp.example | POST | 396 | 593 | 200 |
| … | _16 further requests to the same domain_ | | | | |
| 2026-03-23 14:44:31 | heartbeat.collabapp.example | POST | 308 | 435 | 200 |
| 2026-03-23 14:59:12 | heartbeat.collabapp.example | POST | 614 | 502 | 200 |
| 2026-03-23 15:14:05 | heartbeat.collabapp.example | POST | 551 | 388 | 200 |
| 2026-03-23 15:28:55 | heartbeat.collabapp.example | POST | 687 | 503 | 200 |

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
