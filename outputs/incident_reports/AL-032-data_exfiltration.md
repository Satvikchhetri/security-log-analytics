# AL-032 — Data exfiltration (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_186 uploaded 662 MB on 2026-03-16, 1,140x their median day, mostly to paste-upload-00.example.

| Field | Value |
|---|---|
| Alert | AL-032 |
| Detection | Data exfiltration |
| Severity | critical |
| User | user_186 (Support, normally in Bengaluru, device LT-0186) |
| First seen | 2026-03-16 11:22:01 IST |
| Last seen | 2026-03-16 23:04:06 IST |
| Duration | 0 days 11:42:05 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-03-16 |
| Bytes Out Mb | 661.7 |
| Median Day Mb | 0.58 |
| Multiple Of Median | 1140.1 |
| Robust Z | 3634.6 |
| Top Destination | paste-upload-00.example |
| Top Category | file_sharing |
| Top Destination Mb | 661.2 |
| Requests That Day | 32 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-16 21:53:06 | paste-upload-00.example | POST | 37,638,021 | 5,805 | 200 |
| 2026-03-16 21:55:07 | paste-upload-00.example | POST | 46,342,583 | 5,014 | 200 |
| 2026-03-16 22:01:18 | paste-upload-00.example | POST | 58,360,610 | 4,403 | 200 |
| 2026-03-16 22:03:58 | paste-upload-00.example | POST | 51,093,351 | 5,691 | 200 |
| 2026-03-16 22:04:54 | paste-upload-00.example | POST | 45,745,909 | 3,480 | 200 |
| 2026-03-16 22:14:53 | paste-upload-00.example | POST | 58,457,706 | 3,442 | 200 |
| 2026-03-16 22:19:54 | paste-upload-00.example | POST | 35,530,565 | 1,262 | 200 |
| 2026-03-16 22:25:03 | paste-upload-00.example | POST | 52,893,955 | 5,842 | 200 |
| 2026-03-16 22:27:09 | paste-upload-00.example | POST | 49,594,953 | 3,509 | 200 |
| 2026-03-16 22:27:43 | paste-upload-00.example | POST | 58,224,977 | 2,235 | 200 |
| 2026-03-16 22:30:34 | paste-upload-00.example | POST | 41,276,848 | 4,826 | 200 |
| 2026-03-16 22:46:20 | paste-upload-00.example | POST | 57,850,404 | 3,482 | 200 |
| 2026-03-16 23:02:37 | paste-upload-00.example | POST | 60,618,898 | 2,240 | 200 |
| 2026-03-16 23:04:06 | paste-upload-00.example | POST | 39,642,306 | 5,718 | 200 |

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
