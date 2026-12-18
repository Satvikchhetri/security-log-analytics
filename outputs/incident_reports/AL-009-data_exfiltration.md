# AL-009 — Data exfiltration (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_002 uploaded 1,429 MB on 2026-03-09, 3,238x their median day, mostly to backup-vault.example.

| Field | Value |
|---|---|
| Alert | AL-009 |
| Detection | Data exfiltration |
| Severity | critical |
| User | user_002 (Support, normally in Chennai, device LT-0002) |
| First seen | 2026-03-09 09:15:37 IST |
| Last seen | 2026-03-09 17:23:00 IST |
| Duration | 0 days 08:07:23 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-03-09 |
| Bytes Out Mb | 1428.6 |
| Median Day Mb | 0.441 |
| Multiple Of Median | 3237.8 |
| Robust Z | 7951.4 |
| Top Destination | backup-vault.example |
| Top Category | file_storage |
| Top Destination Mb | 1428.1 |
| Requests That Day | 24 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-09 13:57:18 | backup-vault.example | POST | 190,394,575 | 2,634 | 200 |
| 2026-03-09 14:00:48 | backup-vault.example | POST | 152,592,378 | 2,973 | 200 |
| 2026-03-09 14:02:14 | backup-vault.example | POST | 206,610,509 | 3,020 | 200 |
| 2026-03-09 14:05:08 | backup-vault.example | POST | 199,117,678 | 2,604 | 200 |
| 2026-03-09 14:09:20 | backup-vault.example | POST | 188,452,576 | 4,835 | 200 |
| 2026-03-09 14:11:35 | backup-vault.example | POST | 215,196,257 | 1,258 | 200 |
| 2026-03-09 14:12:28 | backup-vault.example | POST | 147,675,757 | 1,656 | 200 |
| 2026-03-09 14:19:26 | backup-vault.example | POST | 197,475,922 | 4,169 | 200 |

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
