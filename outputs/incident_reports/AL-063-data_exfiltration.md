# AL-063 — Data exfiltration (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_191 uploaded 657 MB on 2026-04-01, 1,183x their median day, mostly to auditor-dataroom.example.

| Field | Value |
|---|---|
| Alert | AL-063 |
| Detection | Data exfiltration |
| Severity | critical |
| User | user_191 (Sales, normally in Ahmedabad, device LT-0191) |
| First seen | 2026-04-01 09:19:37 IST |
| Last seen | 2026-04-01 17:00:59 IST |
| Duration | 0 days 07:41:22 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Date | 2026-04-01 |
| Bytes Out Mb | 656.8 |
| Median Day Mb | 0.555 |
| Multiple Of Median | 1182.9 |
| Robust Z | 2695.2 |
| Top Destination | auditor-dataroom.example |
| Top Category | file_storage |
| Top Destination Mb | 656.5 |
| Requests That Day | 26 |

## Timeline

| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |
|---|---|---|---:|---:|---|
| 2026-04-01 10:52:54 | auditor-dataroom.example | POST | 64,414,727 | 2,738 | 200 |
| 2026-04-01 10:58:04 | auditor-dataroom.example | POST | 69,526,973 | 3,262 | 200 |
| 2026-04-01 11:03:10 | auditor-dataroom.example | POST | 63,241,570 | 1,053 | 200 |
| 2026-04-01 11:03:51 | auditor-dataroom.example | POST | 56,051,067 | 3,496 | 200 |
| 2026-04-01 11:06:21 | auditor-dataroom.example | POST | 72,441,392 | 1,175 | 200 |
| 2026-04-01 11:09:38 | auditor-dataroom.example | POST | 51,989,005 | 4,297 | 200 |
| 2026-04-01 11:14:55 | auditor-dataroom.example | POST | 52,529,693 | 2,751 | 200 |
| 2026-04-01 11:17:22 | auditor-dataroom.example | POST | 73,070,574 | 3,861 | 200 |
| 2026-04-01 11:28:53 | auditor-dataroom.example | POST | 56,273,019 | 3,352 | 200 |
| 2026-04-01 11:38:53 | auditor-dataroom.example | POST | 71,886,855 | 4,676 | 200 |
| 2026-04-01 11:39:53 | auditor-dataroom.example | POST | 56,913,027 | 3,256 | 200 |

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
