# AL-035 — Data exfiltration (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_260 uploaded 182 MB on 2026-03-17, 305x their median day, mostly to fileshare-05.example.

| Field | Value |
|---|---|
| Alert | AL-035 |
| Detection | Data exfiltration |
| Severity | high |
| User | user_260 (Engineering, normally in Bengaluru, device LT-0260) |
| First seen | 2026-03-17 11:23:19 IST |
| Last seen | 2026-03-17 22:53:04 IST |
| Duration | 0 days 11:29:46 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-03-17 |
| Bytes Out Mb | 182.0 |
| Median Day Mb | 0.596 |
| Multiple Of Median | 305.3 |
| Robust Z | 877.4 |
| Top Destination | fileshare-05.example |
| Top Category | file_sharing |
| Top Destination Mb | 180.9 |
| Requests That Day | 34 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-17 21:40:07 | fileshare-05.example | POST | 17,546,302 | 3,378 | 200 |
| 2026-03-17 21:43:43 | fileshare-05.example | POST | 11,215,985 | 3,966 | 200 |
| 2026-03-17 21:49:46 | fileshare-05.example | POST | 16,879,390 | 4,353 | 200 |
| 2026-03-17 21:56:05 | fileshare-05.example | POST | 11,263,772 | 2,212 | 200 |
| 2026-03-17 21:59:13 | fileshare-05.example | POST | 14,721,391 | 1,005 | 200 |
| 2026-03-17 22:00:25 | fileshare-05.example | POST | 13,604,282 | 3,548 | 200 |
| 2026-03-17 22:04:36 | fileshare-05.example | POST | 15,500,989 | 3,210 | 200 |
| 2026-03-17 22:09:16 | fileshare-05.example | POST | 10,705,446 | 2,819 | 200 |
| 2026-03-17 22:13:13 | fileshare-05.example | POST | 13,795,072 | 3,846 | 200 |
| 2026-03-17 22:18:44 | fileshare-05.example | POST | 12,783,661 | 4,737 | 200 |
| 2026-03-17 22:21:04 | fileshare-05.example | POST | 11,755,012 | 3,575 | 200 |
| 2026-03-17 22:39:13 | fileshare-05.example | POST | 11,211,499 | 1,130 | 200 |
| 2026-03-17 22:43:34 | fileshare-05.example | POST | 14,636,994 | 1,786 | 200 |
| 2026-03-17 22:53:04 | fileshare-05.example | POST | 14,071,219 | 1,635 | 200 |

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
