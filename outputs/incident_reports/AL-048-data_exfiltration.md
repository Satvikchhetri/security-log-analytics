# AL-048 — Data exfiltration (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_187 uploaded 216 MB on 2026-03-25, 425x their median day, mostly to fileshare-08.example.

| Field | Value |
|---|---|
| Alert | AL-048 |
| Detection | Data exfiltration |
| Severity | high |
| User | user_187 (Sales, normally in Delhi, device LT-0187) |
| First seen | 2026-03-25 11:13:23 IST |
| Last seen | 2026-03-25 22:22:19 IST |
| Duration | 0 days 11:08:56 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-03-25 |
| Bytes Out Mb | 216.2 |
| Median Day Mb | 0.508 |
| Multiple Of Median | 425.4 |
| Robust Z | 1280.9 |
| Top Destination | fileshare-08.example |
| Top Category | file_sharing |
| Top Destination Mb | 215.9 |
| Requests That Day | 31 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-25 21:17:58 | fileshare-08.example | POST | 14,964,727 | 4,524 | 200 |
| 2026-03-25 21:20:43 | fileshare-08.example | POST | 16,222,048 | 3,697 | 200 |
| 2026-03-25 21:28:24 | fileshare-08.example | POST | 21,067,693 | 1,486 | 200 |
| 2026-03-25 21:29:55 | fileshare-08.example | POST | 21,069,251 | 2,735 | 200 |
| 2026-03-25 21:36:00 | fileshare-08.example | POST | 13,259,377 | 4,145 | 200 |
| 2026-03-25 21:44:18 | fileshare-08.example | POST | 18,377,122 | 3,126 | 200 |
| 2026-03-25 21:45:05 | fileshare-08.example | POST | 16,945,845 | 5,038 | 200 |
| 2026-03-25 21:45:53 | fileshare-08.example | POST | 14,590,759 | 1,428 | 200 |
| 2026-03-25 21:48:34 | fileshare-08.example | POST | 19,220,496 | 4,029 | 200 |
| 2026-03-25 21:54:10 | fileshare-08.example | POST | 20,757,982 | 1,889 | 200 |
| 2026-03-25 21:54:58 | fileshare-08.example | POST | 16,854,145 | 2,103 | 200 |
| 2026-03-25 22:21:27 | fileshare-08.example | POST | 20,769,778 | 2,474 | 200 |
| 2026-03-25 22:22:19 | fileshare-08.example | POST | 12,316,840 | 4,389 | 200 |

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
