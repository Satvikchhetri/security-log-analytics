# AL-027 — Data exfiltration (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_050 uploaded 351 MB on 2026-03-12, 761x their median day, mostly to drive.google.com.

| Field | Value |
|---|---|
| Alert | AL-027 |
| Detection | Data exfiltration |
| Severity | high |
| User | user_050 (Finance, normally in Kochi, device LT-0050) |
| First seen | 2026-03-12 10:07:13 IST |
| Last seen | 2026-03-12 22:23:26 IST |
| Duration | 0 days 12:16:13 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-03-12 |
| Bytes Out Mb | 350.7 |
| Median Day Mb | 0.461 |
| Multiple Of Median | 761.4 |
| Robust Z | 1660.0 |
| Top Destination | drive.google.com |
| Top Category | file_storage |
| Top Destination Mb | 349.4 |
| Requests That Day | 48 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-03-12 20:46:21 | drive.google.com | POST | 20,461,995 | 3,079 | 200 |
| 2026-03-12 20:49:45 | drive.google.com | POST | 21,116,318 | 2,224 | 200 |
| 2026-03-12 20:55:43 | drive.google.com | POST | 22,483,023 | 5,354 | 200 |
| 2026-03-12 21:01:00 | drive.google.com | POST | 14,854,195 | 1,099 | 200 |
| 2026-03-12 21:06:06 | drive.google.com | POST | 24,259,080 | 5,904 | 200 |
| 2026-03-12 21:06:44 | drive.google.com | POST | 17,908,715 | 2,137 | 200 |
| 2026-03-12 21:07:10 | drive.google.com | POST | 14,655,760 | 2,006 | 200 |
| … | _8 further requests to the same domain_ | | | | |
| 2026-03-12 21:54:48 | drive.google.com | POST | 22,198,419 | 1,259 | 200 |
| 2026-03-12 22:03:56 | drive.google.com | POST | 24,303,123 | 2,401 | 200 |
| 2026-03-12 22:17:42 | drive.google.com | POST | 22,656,943 | 4,226 | 200 |
| 2026-03-12 22:23:26 | drive.google.com | POST | 23,723,086 | 5,647 | 200 |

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
