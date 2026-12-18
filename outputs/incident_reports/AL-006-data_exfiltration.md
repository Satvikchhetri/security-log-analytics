# AL-006 — Data exfiltration (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_210 uploaded 862 MB on 2026-03-06, 1,793x their median day, mostly to drive.google.com.

| Field | Value |
|---|---|
| Alert | AL-006 |
| Detection | Data exfiltration |
| Severity | critical |
| User | user_210 (Engineering, normally in Ahmedabad, device LT-0210) |
| First seen | 2026-03-06 10:52:20 IST |
| Last seen | 2026-03-06 20:14:39 IST |
| Duration | 0 days 09:22:19 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-03-06 |
| Bytes Out Mb | 862.4 |
| Median Day Mb | 0.481 |
| Multiple Of Median | 1792.9 |
| Robust Z | 4049.9 |
| Top Destination | drive.google.com |
| Top Category | file_storage |
| Top Destination Mb | 861.9 |
| Requests That Day | 28 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-06 19:33:09 | drive.google.com | POST | 116,274,493 | 4,763 | 200 |
| 2026-03-06 19:38:30 | drive.google.com | POST | 110,202,494 | 1,775 | 200 |
| 2026-03-06 19:43:05 | drive.google.com | POST | 123,441,847 | 5,530 | 200 |
| 2026-03-06 19:44:37 | drive.google.com | POST | 89,320,021 | 2,200 | 200 |
| 2026-03-06 19:48:46 | drive.google.com | POST | 115,907,276 | 2,591 | 200 |
| 2026-03-06 19:51:28 | drive.google.com | POST | 134,901,151 | 3,302 | 200 |
| 2026-03-06 20:10:39 | drive.google.com | POST | 138,073,519 | 5,758 | 200 |
| 2026-03-06 20:14:39 | drive.google.com | POST | 75,697,800 | 1,943 | 200 |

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
