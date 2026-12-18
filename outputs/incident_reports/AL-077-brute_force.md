# AL-077 — Brute force (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** 98 failed logins for user_255 from 185.220.101.234 (Frankfurt).

| Field | Value |
|---|---|
| Alert | AL-077 |
| Detection | Brute force |
| Severity | high |
| User | user_255 (Marketing, normally in Delhi, device LT-0255) |
| First seen | 2026-04-10 04:02:07 IST |
| Last seen | 2026-04-10 04:14:02 IST |
| Duration | 0 days 00:11:55 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Source Ip | 185.220.101.234 |
| City | Frankfurt |
| Failed Attempts | 98 |
| Window Minutes | 11.9 |
| Rules Fired | >=10 failures in 10 min, >=25 failures in 360 min |
| Success From Same Ip | False |
| Devices | unknown |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-04-10 04:02:07 | login_failure | Frankfurt | 185.220.101.234 | no | unknown |
| 2026-04-10 04:02:08 | login_failure | Frankfurt | 185.220.101.234 | no | unknown |
| 2026-04-10 04:02:08 | login_failure | Frankfurt | 185.220.101.234 | no | unknown |
| 2026-04-10 04:02:25 | login_failure | Frankfurt | 185.220.101.234 | no | unknown |
| 2026-04-10 04:02:35 | login_failure | Frankfurt | 185.220.101.234 | no | unknown |
| … | _88 further attempts in between_ | | | |
| 2026-04-10 04:13:12 | login_failure | Frankfurt | 185.220.101.234 | no | unknown |
| 2026-04-10 04:13:51 | login_failure | Frankfurt | 185.220.101.234 | no | unknown |
| 2026-04-10 04:13:57 | login_failure | Frankfurt | 185.220.101.234 | no | unknown |
| 2026-04-10 04:14:01 | login_failure | Frankfurt | 185.220.101.234 | no | unknown |
| 2026-04-10 04:14:02 | login_failure | Frankfurt | 185.220.101.234 | no | unknown |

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
