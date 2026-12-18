# AL-067 — Data exfiltration (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_253 uploaded 270 MB on 2026-04-02, 604x their median day, mostly to paste-upload-06.example.

| Field | Value |
|---|---|
| Alert | AL-067 |
| Detection | Data exfiltration |
| Severity | high |
| User | user_253 (Engineering, normally in Delhi, device LT-0253) |
| First seen | 2026-04-02 10:53:27 IST |
| Last seen | 2026-04-02 21:42:15 IST |
| Duration | 0 days 10:48:48 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-04-02 |
| Bytes Out Mb | 269.6 |
| Median Day Mb | 0.446 |
| Multiple Of Median | 604.1 |
| Robust Z | 898.9 |
| Top Destination | paste-upload-06.example |
| Top Category | file_sharing |
| Top Destination Mb | 269.3 |
| Requests That Day | 30 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-04-02 20:57:37 | paste-upload-06.example | POST | 33,065,353 | 1,037 | 200 |
| 2026-04-02 21:00:25 | paste-upload-06.example | POST | 26,906,980 | 1,637 | 200 |
| 2026-04-02 21:04:05 | paste-upload-06.example | POST | 34,683,610 | 2,389 | 200 |
| 2026-04-02 21:10:16 | paste-upload-06.example | POST | 31,666,156 | 5,679 | 200 |
| 2026-04-02 21:10:24 | paste-upload-06.example | POST | 28,612,756 | 1,650 | 200 |
| 2026-04-02 21:29:03 | paste-upload-06.example | POST | 23,390,374 | 2,529 | 200 |
| 2026-04-02 21:31:36 | paste-upload-06.example | POST | 26,153,428 | 2,314 | 200 |
| 2026-04-02 21:31:39 | paste-upload-06.example | POST | 26,117,170 | 2,840 | 200 |
| 2026-04-02 21:31:40 | paste-upload-06.example | POST | 22,650,387 | 1,592 | 200 |
| 2026-04-02 21:42:15 | paste-upload-06.example | POST | 29,102,191 | 1,065 | 200 |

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
