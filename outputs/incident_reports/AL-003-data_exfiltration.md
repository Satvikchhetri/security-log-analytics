# AL-003 — Data exfiltration (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_007 uploaded 2,267 MB on 2026-03-05, 4,290x their median day, mostly to drive.google.com.

| Field | Value |
|---|---|
| Alert | AL-003 |
| Detection | Data exfiltration |
| Severity | critical |
| User | user_007 (Support, normally in Ahmedabad, device LT-0007) |
| First seen | 2026-03-05 09:57:50 IST |
| Last seen | 2026-03-05 23:24:48 IST |
| Duration | 0 days 13:26:59 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-03-05 |
| Bytes Out Mb | 2267.0 |
| Median Day Mb | 0.528 |
| Multiple Of Median | 4289.9 |
| Robust Z | 11593.2 |
| Top Destination | drive.google.com |
| Top Category | file_storage |
| Top Destination Mb | 2266.6 |
| Requests That Day | 32 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-05 22:18:14 | drive.google.com | POST | 166,863,986 | 5,997 | 200 |
| 2026-03-05 22:21:06 | drive.google.com | POST | 181,530,276 | 2,486 | 200 |
| 2026-03-05 22:26:57 | drive.google.com | POST | 140,078,219 | 1,114 | 200 |
| 2026-03-05 22:28:16 | drive.google.com | POST | 173,524,083 | 1,579 | 200 |
| 2026-03-05 22:32:55 | drive.google.com | POST | 190,200,499 | 5,850 | 200 |
| 2026-03-05 22:37:28 | drive.google.com | POST | 208,568,349 | 5,117 | 200 |
| 2026-03-05 22:41:20 | drive.google.com | POST | 138,694,990 | 2,117 | 200 |
| 2026-03-05 22:41:54 | drive.google.com | POST | 225,774,842 | 4,388 | 200 |
| 2026-03-05 22:45:17 | drive.google.com | POST | 177,118,968 | 2,756 | 200 |
| 2026-03-05 23:00:34 | drive.google.com | POST | 217,546,603 | 1,325 | 200 |
| 2026-03-05 23:16:22 | drive.google.com | POST | 204,946,864 | 3,981 | 200 |
| 2026-03-05 23:18:23 | drive.google.com | POST | 201,876,840 | 1,265 | 200 |
| 2026-03-05 23:24:48 | drive.google.com | POST | 149,987,382 | 1,074 | 200 |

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
