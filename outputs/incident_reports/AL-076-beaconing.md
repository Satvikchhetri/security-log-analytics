# AL-076 — Beaconing (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_172 contacted heartbeat.collabapp.example 32 times every ~15 min (interval CV 0.02).

| Field | Value |
|---|---|
| Alert | AL-076 |
| Detection | Beaconing |
| Severity | medium |
| User | user_172 (Finance, normally in Chennai, device LT-0172) |
| First seen | 2026-04-09 09:00:00 IST |
| Last seen | 2026-04-09 16:46:05 IST |
| Duration | 0 days 07:46:05 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| Domain | heartbeat.collabapp.example |
| Category | collaboration |
| Requests | 32 |
| Median Interval Minutes | 15.1 |
| Interval Cv | 0.016 |
| Mean Bytes Out | 537 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-04-09 09:00:00 | heartbeat.collabapp.example | POST | 577 | 506 | 200 |
| 2026-04-09 09:15:03 | heartbeat.collabapp.example | POST | 550 | 521 | 200 |
| 2026-04-09 09:29:51 | heartbeat.collabapp.example | POST | 392 | 375 | 200 |
| 2026-04-09 09:44:44 | heartbeat.collabapp.example | POST | 353 | 307 | 200 |
| 2026-04-09 09:59:20 | heartbeat.collabapp.example | POST | 588 | 694 | 200 |
| 2026-04-09 10:14:21 | heartbeat.collabapp.example | POST | 517 | 508 | 200 |
| 2026-04-09 10:29:40 | heartbeat.collabapp.example | POST | 364 | 614 | 200 |
| … | _21 further requests to the same domain_ | | | | |
| 2026-04-09 16:00:59 | heartbeat.collabapp.example | POST | 689 | 390 | 200 |
| 2026-04-09 16:16:06 | heartbeat.collabapp.example | POST | 301 | 574 | 200 |
| 2026-04-09 16:31:27 | heartbeat.collabapp.example | POST | 400 | 614 | 200 |
| 2026-04-09 16:46:05 | heartbeat.collabapp.example | POST | 542 | 409 | 200 |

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
