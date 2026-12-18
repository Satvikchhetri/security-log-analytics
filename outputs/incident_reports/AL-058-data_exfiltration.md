# AL-058 — Data exfiltration (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_014 uploaded 745 MB on 2026-03-30, 1,507x their median day, mostly to paste-upload-03.example.

| Field | Value |
|---|---|
| Alert | AL-058 |
| Detection | Data exfiltration |
| Severity | critical |
| User | user_014 (Sales, normally in Pune, device LT-0014) |
| First seen | 2026-03-30 09:33:23 IST |
| Last seen | 2026-03-30 22:33:05 IST |
| Duration | 0 days 12:59:41 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-03-30 |
| Bytes Out Mb | 744.9 |
| Median Day Mb | 0.494 |
| Multiple Of Median | 1507.4 |
| Robust Z | 3567.4 |
| Top Destination | paste-upload-03.example |
| Top Category | file_sharing |
| Top Destination Mb | 744.5 |
| Requests That Day | 34 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-30 21:32:40 | paste-upload-03.example | POST | 53,554,902 | 2,035 | 200 |
| 2026-03-30 21:36:07 | paste-upload-03.example | POST | 76,834,083 | 1,825 | 200 |
| 2026-03-30 21:43:13 | paste-upload-03.example | POST | 52,459,570 | 3,174 | 200 |
| 2026-03-30 21:43:51 | paste-upload-03.example | POST | 53,555,770 | 5,016 | 200 |
| 2026-03-30 21:49:20 | paste-upload-03.example | POST | 57,946,558 | 2,893 | 200 |
| 2026-03-30 21:56:16 | paste-upload-03.example | POST | 63,282,053 | 3,816 | 200 |
| 2026-03-30 21:58:54 | paste-upload-03.example | POST | 62,437,633 | 2,749 | 200 |
| 2026-03-30 22:02:38 | paste-upload-03.example | POST | 72,837,605 | 3,516 | 200 |
| 2026-03-30 22:12:57 | paste-upload-03.example | POST | 79,649,175 | 2,995 | 200 |
| 2026-03-30 22:29:06 | paste-upload-03.example | POST | 72,292,851 | 4,507 | 200 |
| 2026-03-30 22:30:36 | paste-upload-03.example | POST | 51,398,925 | 4,332 | 200 |
| 2026-03-30 22:33:05 | paste-upload-03.example | POST | 84,456,943 | 1,775 | 200 |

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
