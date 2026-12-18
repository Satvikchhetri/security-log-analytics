# AL-069 — Data exfiltration (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_121 uploaded 648 MB on 2026-04-03, 1,311x their median day, mostly to drive.google.com.

| Field | Value |
|---|---|
| Alert | AL-069 |
| Detection | Data exfiltration |
| Severity | critical |
| User | user_121 (Operations, normally in Kolkata, device LT-0121) |
| First seen | 2026-04-03 09:06:38 IST |
| Last seen | 2026-04-03 22:58:09 IST |
| Duration | 0 days 13:51:32 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-04-03 |
| Bytes Out Mb | 648.3 |
| Median Day Mb | 0.494 |
| Multiple Of Median | 1311.3 |
| Robust Z | 3030.0 |
| Top Destination | drive.google.com |
| Top Category | file_storage |
| Top Destination Mb | 647.9 |
| Requests That Day | 37 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-04-03 21:48:01 | drive.google.com | POST | 63,328,668 | 3,507 | 200 |
| 2026-04-03 21:54:45 | drive.google.com | POST | 54,037,611 | 3,300 | 200 |
| 2026-04-03 21:56:22 | drive.google.com | POST | 49,658,366 | 2,572 | 200 |
| 2026-04-03 21:57:33 | drive.google.com | POST | 41,926,765 | 2,931 | 200 |
| 2026-04-03 22:05:20 | drive.google.com | POST | 61,670,622 | 4,404 | 200 |
| 2026-04-03 22:05:22 | drive.google.com | POST | 45,262,637 | 2,499 | 200 |
| 2026-04-03 22:10:40 | drive.google.com | POST | 61,710,960 | 4,508 | 200 |
| 2026-04-03 22:21:33 | drive.google.com | POST | 40,296,750 | 3,318 | 200 |
| 2026-04-03 22:27:54 | drive.google.com | POST | 44,714,542 | 5,497 | 200 |
| 2026-04-03 22:30:29 | drive.google.com | POST | 64,358,237 | 5,329 | 200 |
| 2026-04-03 22:37:51 | drive.google.com | POST | 60,909,754 | 2,676 | 200 |
| 2026-04-03 22:52:18 | drive.google.com | POST | 48,618,959 | 5,084 | 200 |
| 2026-04-03 22:58:09 | drive.google.com | POST | 42,856,506 | 4,923 | 200 |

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
