# AL-062 — Brute force (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** 12 failed logins for user_027 from 103.27.9.155 (Mumbai) followed by a success from the same IP.

| Field | Value |
|---|---|
| Alert | AL-062 |
| Detection | Brute force |
| Severity | critical |
| User | user_027 (Finance, normally in Mumbai, device LT-0027) |
| First seen | 2026-04-01 08:59:00 IST |
| Last seen | 2026-04-01 09:05:20 IST |
| Duration | 0 days 00:06:20 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Source Ip | 103.27.9.155 |
| City | Mumbai |
| Failed Attempts | 12 |
| Window Minutes | 6.3 |
| Rules Fired | >=10 failures in 10 min |
| Success From Same Ip | True |
| Devices | LT-0027 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-04-01 08:59:00 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 08:59:19 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 08:59:40 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 09:00:12 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 09:00:47 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 09:01:52 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 09:01:56 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 09:01:56 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 09:03:40 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 09:03:45 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 09:04:45 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 09:05:20 | login_failure | Mumbai | 103.27.9.155 | no | LT-0027 |
| 2026-04-01 09:11:20 | login_success | Mumbai | 103.27.9.155 | yes | LT-0027 |
| 2026-04-01 09:43:51 | login_success | Mumbai | 103.27.9.155 | yes | LT-0027 |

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
