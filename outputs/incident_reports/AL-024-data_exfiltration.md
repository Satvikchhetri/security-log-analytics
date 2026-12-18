# AL-024 — Data exfiltration (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_180 uploaded 874 MB on 2026-03-11, 1,648x their median day, mostly to client-portal.example.

| Field | Value |
|---|---|
| Alert | AL-024 |
| Detection | Data exfiltration |
| Severity | critical |
| User | user_180 (Engineering, normally in Kolkata, device LT-0180) |
| First seen | 2026-03-11 13:22:59 IST |
| Last seen | 2026-03-11 14:37:42 IST |
| Duration | 0 days 01:14:43 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-03-11 |
| Bytes Out Mb | 874.4 |
| Median Day Mb | 0.531 |
| Multiple Of Median | 1647.7 |
| Robust Z | 3943.9 |
| Top Destination | client-portal.example |
| Top Category | file_storage |
| Top Destination Mb | 874.4 |
| Requests That Day | 16 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-11 13:22:59 | client-portal.example | POST | 65,276,523 | 3,888 | 200 |
| 2026-03-11 13:26:10 | client-portal.example | POST | 48,261,317 | 4,372 | 200 |
| 2026-03-11 13:33:08 | client-portal.example | POST | 54,850,089 | 4,426 | 200 |
| 2026-03-11 13:34:21 | client-portal.example | POST | 48,590,107 | 1,151 | 200 |
| 2026-03-11 13:40:31 | client-portal.example | POST | 58,204,520 | 2,139 | 200 |
| 2026-03-11 13:41:44 | client-portal.example | POST | 57,727,187 | 2,724 | 200 |
| 2026-03-11 13:45:06 | client-portal.example | POST | 57,196,871 | 3,328 | 200 |
| … | _5 further requests to the same domain_ | | | | |
| 2026-03-11 14:07:07 | client-portal.example | POST | 65,078,838 | 1,156 | 200 |
| 2026-03-11 14:19:03 | client-portal.example | POST | 61,165,373 | 1,812 | 200 |
| 2026-03-11 14:31:37 | client-portal.example | POST | 56,419,447 | 2,219 | 200 |
| 2026-03-11 14:37:42 | client-portal.example | POST | 47,397,399 | 3,254 | 200 |

## Innocent explanations to rule out first

- A client deliverable, audit pack, campaign video or backup verification.
- A migration or sync client catching up after leave.
- Legal discovery or regulator submission.

## Triage checks

1. What is the destination, and has this user sent anything there before?
2. Does the volume match a known project, and can the manager confirm it?
3. Was the data staged first — archives created, shares browsed?
4. Is the user leaving, or on a performance plan? (Ask HR through the proper channel.)

## Recommended actions if it holds up

1. Preserve proxy, DLP and file-access logs before retention eats them.
2. Suspend the destination and the session if the user can't explain it.
3. Scope what left: file names, classification, and whether personal data is involved.
4. Involve legal/privacy early if regulated data may be in scope.

## Analyst disposition

- [ ] True positive — incident opened:
- [ ] Benign true positive — real activity, authorised:
- [ ] False positive — rule or data problem, tuning note:
- Analyst / date / time to triage:
