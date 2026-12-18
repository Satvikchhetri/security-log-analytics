# AL-057 — Beaconing (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_104 contacted heartbeat.collabapp.example 28 times every ~15 min (interval CV 0.02).

| Field | Value |
|---|---|
| Alert | AL-057 |
| Detection | Beaconing |
| Severity | medium |
| User | user_104 (Support, normally in Bengaluru, device LT-0104) |
| First seen | 2026-03-30 09:00:00 IST |
| Last seen | 2026-03-30 15:45:19 IST |
| Duration | 0 days 06:45:20 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | heartbeat.collabapp.example |
| Category | collaboration |
| Requests | 28 |
| Median Interval Minutes | 15.0 |
| Interval Cv | 0.015 |
| Mean Bytes Out | 470 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-30 09:00:00 | heartbeat.collabapp.example | POST | 471 | 515 | 200 |
| 2026-03-30 09:15:04 | heartbeat.collabapp.example | POST | 335 | 589 | 200 |
| 2026-03-30 09:29:39 | heartbeat.collabapp.example | POST | 438 | 365 | 200 |
| 2026-03-30 09:45:00 | heartbeat.collabapp.example | POST | 302 | 311 | 200 |
| 2026-03-30 10:00:12 | heartbeat.collabapp.example | POST | 423 | 439 | 200 |
| 2026-03-30 10:15:33 | heartbeat.collabapp.example | POST | 311 | 464 | 200 |
| 2026-03-30 10:30:19 | heartbeat.collabapp.example | POST | 306 | 380 | 200 |
| … | _17 further requests to the same domain_ | | | | |
| 2026-03-30 15:00:25 | heartbeat.collabapp.example | POST | 342 | 687 | 200 |
| 2026-03-30 15:15:30 | heartbeat.collabapp.example | POST | 437 | 566 | 200 |
| 2026-03-30 15:30:24 | heartbeat.collabapp.example | POST | 398 | 507 | 200 |
| 2026-03-30 15:45:19 | heartbeat.collabapp.example | POST | 440 | 685 | 200 |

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
