# AL-031 — Beaconing (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_025 contacted heartbeat.collabapp.example 32 times every ~15 min (interval CV 0.02).

| Field | Value |
|---|---|
| Alert | AL-031 |
| Detection | Beaconing |
| Severity | medium |
| User | user_025 (Operations, normally in Bengaluru, device LT-0025) |
| First seen | 2026-03-13 09:00:00 IST |
| Last seen | 2026-03-13 16:45:59 IST |
| Duration | 0 days 07:46:00 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | heartbeat.collabapp.example |
| Category | collaboration |
| Requests | 32 |
| Median Interval Minutes | 15.0 |
| Interval Cv | 0.017 |
| Mean Bytes Out | 512 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-13 09:00:00 | heartbeat.collabapp.example | POST | 327 | 628 | 200 |
| 2026-03-13 09:15:15 | heartbeat.collabapp.example | POST | 756 | 692 | 200 |
| 2026-03-13 09:29:53 | heartbeat.collabapp.example | POST | 303 | 382 | 200 |
| 2026-03-13 09:44:29 | heartbeat.collabapp.example | POST | 664 | 491 | 200 |
| 2026-03-13 09:59:16 | heartbeat.collabapp.example | POST | 580 | 377 | 200 |
| 2026-03-13 10:14:39 | heartbeat.collabapp.example | POST | 513 | 346 | 200 |
| 2026-03-13 10:30:00 | heartbeat.collabapp.example | POST | 341 | 683 | 200 |
| … | _21 further requests to the same domain_ | | | | |
| 2026-03-13 16:00:35 | heartbeat.collabapp.example | POST | 466 | 558 | 200 |
| 2026-03-13 16:15:56 | heartbeat.collabapp.example | POST | 623 | 670 | 200 |
| 2026-03-13 16:31:12 | heartbeat.collabapp.example | POST | 401 | 624 | 200 |
| 2026-03-13 16:45:59 | heartbeat.collabapp.example | POST | 602 | 536 | 200 |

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
