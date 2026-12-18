# AL-070 — Brute force (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** 16 failed logins for user_275 from 103.72.56.220 (Kochi) followed by a success from the same IP.

| Field | Value |
|---|---|
| Alert | AL-070 |
| Detection | Brute force |
| Severity | critical |
| User | user_275 (Engineering, normally in Kochi, device LT-0275) |
| First seen | 2026-04-03 10:18:07 IST |
| Last seen | 2026-04-03 10:26:13 IST |
| Duration | 0 days 00:08:05 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Source Ip | 103.72.56.220 |
| City | Kochi |
| Failed Attempts | 16 |
| Window Minutes | 8.1 |
| Rules Fired | >=10 failures in 10 min |
| Success From Same Ip | True |
| Devices | LT-0275 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-04-03 09:27:09 | login_success | Kochi | 103.72.56.220 | yes | LT-0275 |
| 2026-04-03 10:18:07 | login_failure | Kochi | 103.72.56.220 | no | LT-0275 |
| 2026-04-03 10:18:59 | login_failure | Kochi | 103.72.56.220 | no | LT-0275 |
| 2026-04-03 10:19:08 | login_failure | Kochi | 103.72.56.220 | no | LT-0275 |
| 2026-04-03 10:19:21 | login_failure | Kochi | 103.72.56.220 | no | LT-0275 |
| … | _8 further attempts in between_ | | | |
| 2026-04-03 10:25:11 | login_failure | Kochi | 103.72.56.220 | no | LT-0275 |
| 2026-04-03 10:25:27 | login_failure | Kochi | 103.72.56.220 | no | LT-0275 |
| 2026-04-03 10:26:00 | login_failure | Kochi | 103.72.56.220 | no | LT-0275 |
| 2026-04-03 10:26:13 | login_failure | Kochi | 103.72.56.220 | no | LT-0275 |
| 2026-04-03 10:32:13 | login_success | Kochi | 103.72.56.220 | yes | LT-0275 |

## Innocent explanations to rule out first

- The user forgot a password after a reset or a holiday and kept retrying from their own device.
- A phone or mail client still holding an old password, retrying in the background.
- A shared service account whose secret was rotated.

## Triage checks

1. Is the source IP one this user has ever logged in from?
2. Did any attempt succeed, and was MFA satisfied?
3. Are other accounts being tried from the same IP (spraying)?
4. What did the account touch in the two hours after the burst?

## Recommended actions if it holds up

1. Force a password reset and revoke refresh tokens if any attempt succeeded.
2. Block or rate-limit the source IP at the identity provider.
3. Confirm MFA enrolment and check for newly added factors.
4. Hunt the same IP and user-agent across all accounts for 30 days.

## Analyst disposition

- [ ] True positive — incident opened:
- [ ] Benign true positive — real activity, authorised:
- [ ] False positive — rule or data problem, tuning note:
- Analyst / date / time to triage:
