# AL-021 — Beaconing (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_264 contacted heartbeat.collabapp.example 29 times every ~15 min (interval CV 0.02).

| Field | Value |
|---|---|
| Alert | AL-021 |
| Detection | Beaconing |
| Severity | medium |
| User | user_264 (IT, normally in Bengaluru, device LT-0264) |
| First seen | 2026-03-11 09:00:00 IST |
| Last seen | 2026-03-11 15:58:56 IST |
| Duration | 0 days 06:58:56 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | heartbeat.collabapp.example |
| Category | collaboration |
| Requests | 29 |
| Median Interval Minutes | 15.0 |
| Interval Cv | 0.017 |
| Mean Bytes Out | 530 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-11 09:00:00 | heartbeat.collabapp.example | POST | 569 | 580 | 200 |
| 2026-03-11 09:15:14 | heartbeat.collabapp.example | POST | 711 | 426 | 200 |
| 2026-03-11 09:30:19 | heartbeat.collabapp.example | POST | 330 | 442 | 200 |
| 2026-03-11 09:45:08 | heartbeat.collabapp.example | POST | 318 | 442 | 200 |
| 2026-03-11 10:00:09 | heartbeat.collabapp.example | POST | 730 | 520 | 200 |
| 2026-03-11 10:15:15 | heartbeat.collabapp.example | POST | 316 | 581 | 200 |
| 2026-03-11 10:30:10 | heartbeat.collabapp.example | POST | 583 | 413 | 200 |
| … | _18 further requests to the same domain_ | | | | |
| 2026-03-11 15:13:55 | heartbeat.collabapp.example | POST | 717 | 606 | 200 |
| 2026-03-11 15:28:34 | heartbeat.collabapp.example | POST | 415 | 527 | 200 |
| 2026-03-11 15:43:41 | heartbeat.collabapp.example | POST | 346 | 596 | 200 |
| 2026-03-11 15:58:56 | heartbeat.collabapp.example | POST | 367 | 417 | 200 |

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
