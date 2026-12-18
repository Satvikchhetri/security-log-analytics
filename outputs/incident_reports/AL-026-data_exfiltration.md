# AL-026 — Data exfiltration (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_056 uploaded 184 MB on 2026-03-12, 410x their median day, mostly to lms-upload.example.

| Field | Value |
|---|---|
| Alert | AL-026 |
| Detection | Data exfiltration |
| Severity | high |
| User | user_056 (Support, normally in Delhi, device LT-0056) |
| First seen | 2026-03-12 09:51:06 IST |
| Last seen | 2026-03-12 17:03:38 IST |
| Duration | 0 days 07:12:32 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-03-12 |
| Bytes Out Mb | 184.3 |
| Median Day Mb | 0.449 |
| Multiple Of Median | 410.1 |
| Robust Z | 868.0 |
| Top Destination | lms-upload.example |
| Top Category | file_storage |
| Top Destination Mb | 184.0 |
| Requests That Day | 32 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-12 11:19:48 | lms-upload.example | POST | 14,129,218 | 4,561 | 200 |
| 2026-03-12 11:22:12 | lms-upload.example | POST | 13,590,616 | 2,916 | 200 |
| 2026-03-12 11:26:07 | lms-upload.example | POST | 15,235,561 | 4,829 | 200 |
| 2026-03-12 11:28:22 | lms-upload.example | POST | 15,162,620 | 3,899 | 200 |
| 2026-03-12 11:35:07 | lms-upload.example | POST | 12,215,626 | 2,608 | 200 |
| 2026-03-12 11:35:38 | lms-upload.example | POST | 12,778,172 | 4,134 | 200 |
| 2026-03-12 11:39:11 | lms-upload.example | POST | 12,604,001 | 4,780 | 200 |
| 2026-03-12 11:45:22 | lms-upload.example | POST | 12,510,890 | 4,538 | 200 |
| 2026-03-12 11:58:01 | lms-upload.example | POST | 12,105,236 | 4,956 | 200 |
| 2026-03-12 11:58:21 | lms-upload.example | POST | 14,102,421 | 2,012 | 200 |
| 2026-03-12 12:02:07 | lms-upload.example | POST | 15,535,963 | 1,118 | 200 |
| 2026-03-12 12:02:54 | lms-upload.example | POST | 11,285,912 | 3,866 | 200 |
| 2026-03-12 12:04:50 | lms-upload.example | POST | 15,619,007 | 3,900 | 200 |
| 2026-03-12 12:12:56 | lms-upload.example | POST | 16,070,507 | 3,491 | 200 |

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
