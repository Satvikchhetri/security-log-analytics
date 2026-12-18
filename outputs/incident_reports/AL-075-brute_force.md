# AL-075 — Brute force (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** 36 failed logins for user_220 from 185.86.151.68 (London).

| Field | Value |
|---|---|
| Alert | AL-075 |
| Detection | Brute force |
| Severity | medium |
| User | user_220 (Operations, normally in Pune, device LT-0220) |
| First seen | 2026-04-08 04:28:36 IST |
| Last seen | 2026-04-08 07:18:12 IST |
| Duration | 0 days 02:49:37 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| Source Ip | 185.86.151.68 |
| City | London |
| Failed Attempts | 36 |
| Window Minutes | 169.6 |
| Rules Fired | >=25 failures in 360 min |
| Success From Same Ip | False |
| Devices | unknown |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-04-08 04:28:36 | login_failure | London | 185.86.151.68 | no | unknown |
| 2026-04-08 04:30:17 | login_failure | London | 185.86.151.68 | no | unknown |
| 2026-04-08 04:33:16 | login_failure | London | 185.86.151.68 | no | unknown |
| 2026-04-08 04:43:20 | login_failure | London | 185.86.151.68 | no | unknown |
| 2026-04-08 04:49:08 | login_failure | London | 185.86.151.68 | no | unknown |
| … | _26 further attempts in between_ | | | |
| 2026-04-08 07:05:40 | login_failure | London | 185.86.151.68 | no | unknown |
| 2026-04-08 07:08:34 | login_failure | London | 185.86.151.68 | no | unknown |
| 2026-04-08 07:10:53 | login_failure | London | 185.86.151.68 | no | unknown |
| 2026-04-08 07:11:05 | login_failure | London | 185.86.151.68 | no | unknown |
| 2026-04-08 07:18:12 | login_failure | London | 185.86.151.68 | no | unknown |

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
