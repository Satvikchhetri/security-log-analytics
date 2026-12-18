# AL-030 — Brute force (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** 36 failed logins for user_013 from 185.220.101.103 (Frankfurt).

| Field | Value |
|---|---|
| Alert | AL-030 |
| Detection | Brute force |
| Severity | medium |
| User | user_013 (Sales, normally in Kolkata, device LT-0013) |
| First seen | 2026-03-13 02:15:45 IST |
| Last seen | 2026-03-13 04:47:16 IST |
| Duration | 0 days 02:31:30 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| Source Ip | 185.220.101.103 |
| City | Frankfurt |
| Failed Attempts | 36 |
| Window Minutes | 151.5 |
| Rules Fired | >=25 failures in 360 min |
| Success From Same Ip | False |
| Devices | unknown |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-13 02:15:45 | login_failure | Frankfurt | 185.220.101.103 | no | unknown |
| 2026-03-13 02:20:31 | login_failure | Frankfurt | 185.220.101.103 | no | unknown |
| 2026-03-13 02:26:08 | login_failure | Frankfurt | 185.220.101.103 | no | unknown |
| 2026-03-13 02:29:57 | login_failure | Frankfurt | 185.220.101.103 | no | unknown |
| 2026-03-13 02:30:44 | login_failure | Frankfurt | 185.220.101.103 | no | unknown |
| … | _26 further attempts in between_ | | | |
| 2026-03-13 04:27:16 | login_failure | Frankfurt | 185.220.101.103 | no | unknown |
| 2026-03-13 04:35:52 | login_failure | Frankfurt | 185.220.101.103 | no | unknown |
| 2026-03-13 04:36:33 | login_failure | Frankfurt | 185.220.101.103 | no | unknown |
| 2026-03-13 04:42:07 | login_failure | Frankfurt | 185.220.101.103 | no | unknown |
| 2026-03-13 04:47:16 | login_failure | Frankfurt | 185.220.101.103 | no | unknown |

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
