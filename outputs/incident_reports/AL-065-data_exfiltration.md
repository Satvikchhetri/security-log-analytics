# AL-065 — Data exfiltration (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_054 uploaded 423 MB on 2026-04-01, 737x their median day, mostly to auditor-dataroom.example.

| Field | Value |
|---|---|
| Alert | AL-065 |
| Detection | Data exfiltration |
| Severity | high |
| User | user_054 (Support, normally in Mumbai, device LT-0054) |
| First seen | 2026-04-01 11:47:10 IST |
| Last seen | 2026-04-01 19:28:17 IST |
| Duration | 0 days 07:41:07 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-04-01 |
| Bytes Out Mb | 422.5 |
| Median Day Mb | 0.573 |
| Multiple Of Median | 737.4 |
| Robust Z | 1743.8 |
| Top Destination | auditor-dataroom.example |
| Top Category | file_storage |
| Top Destination Mb | 422.2 |
| Requests That Day | 37 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-04-01 13:00:53 | auditor-dataroom.example | POST | 30,840,459 | 4,765 | 200 |
| 2026-04-01 13:06:07 | auditor-dataroom.example | POST | 30,367,376 | 3,650 | 200 |
| 2026-04-01 13:06:31 | auditor-dataroom.example | POST | 24,446,931 | 3,577 | 200 |
| 2026-04-01 13:12:53 | auditor-dataroom.example | POST | 23,567,612 | 1,174 | 200 |
| 2026-04-01 13:15:03 | auditor-dataroom.example | POST | 21,777,365 | 4,013 | 200 |
| 2026-04-01 13:18:14 | auditor-dataroom.example | POST | 30,840,500 | 3,455 | 200 |
| 2026-04-01 13:20:26 | auditor-dataroom.example | POST | 25,948,743 | 1,302 | 200 |
| … | _6 further requests to the same domain_ | | | | |
| 2026-04-01 13:55:35 | auditor-dataroom.example | POST | 24,019,156 | 1,976 | 200 |
| 2026-04-01 14:02:53 | auditor-dataroom.example | POST | 22,661,985 | 1,395 | 200 |
| 2026-04-01 14:07:08 | auditor-dataroom.example | POST | 25,507,569 | 1,852 | 200 |
| 2026-04-01 14:14:11 | auditor-dataroom.example | POST | 30,996,470 | 1,936 | 200 |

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
