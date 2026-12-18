# AL-043 — Data exfiltration (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_145 uploaded 261 MB on 2026-03-20, 454x their median day, mostly to client-portal.example.

| Field | Value |
|---|---|
| Alert | AL-043 |
| Detection | Data exfiltration |
| Severity | high |
| User | user_145 (Sales, normally in Jaipur, device LT-0145) |
| First seen | 2026-03-20 11:33:13 IST |
| Last seen | 2026-03-20 19:14:44 IST |
| Duration | 0 days 07:41:31 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-03-20 |
| Bytes Out Mb | 260.7 |
| Median Day Mb | 0.575 |
| Multiple Of Median | 453.5 |
| Robust Z | 1916.7 |
| Top Destination | client-portal.example |
| Top Category | file_storage |
| Top Destination Mb | 260.1 |
| Requests That Day | 34 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-20 14:45:45 | client-portal.example | POST | 33,180,800 | 3,978 | 200 |
| 2026-03-20 14:51:32 | client-portal.example | POST | 24,407,288 | 4,196 | 200 |
| 2026-03-20 14:53:27 | client-portal.example | POST | 25,010,174 | 3,660 | 200 |
| 2026-03-20 14:53:33 | client-portal.example | POST | 31,573,980 | 3,469 | 200 |
| 2026-03-20 14:54:40 | client-portal.example | POST | 35,925,439 | 4,920 | 200 |
| 2026-03-20 15:05:10 | client-portal.example | POST | 34,590,568 | 1,601 | 200 |
| 2026-03-20 15:08:50 | client-portal.example | POST | 30,554,926 | 3,032 | 200 |
| 2026-03-20 15:09:29 | client-portal.example | POST | 28,273,486 | 1,245 | 200 |
| 2026-03-20 15:16:39 | client-portal.example | POST | 29,250,396 | 2,816 | 200 |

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
