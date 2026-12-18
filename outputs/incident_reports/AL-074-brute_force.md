# AL-074 — Brute force (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** 28 failed logins for user_053 from 185.220.101.238 (Frankfurt).

| Field | Value |
|---|---|
| Alert | AL-074 |
| Detection | Brute force |
| Severity | medium |
| User | user_053 (Sales, normally in Delhi, device LT-0053) |
| First seen | 2026-04-08 03:23:44 IST |
| Last seen | 2026-04-08 04:02:48 IST |
| Duration | 0 days 00:39:04 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| Source Ip | 185.220.101.238 |
| City | Frankfurt |
| Failed Attempts | 28 |
| Window Minutes | 39.1 |
| Rules Fired | >=10 failures in 10 min, >=25 failures in 360 min |
| Success From Same Ip | False |
| Devices | unknown |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-04-08 03:23:44 | login_failure | Frankfurt | 185.220.101.238 | no | unknown |
| 2026-04-08 03:25:17 | login_failure | Frankfurt | 185.220.101.238 | no | unknown |
| 2026-04-08 03:27:36 | login_failure | Frankfurt | 185.220.101.238 | no | unknown |
| 2026-04-08 03:28:06 | login_failure | Frankfurt | 185.220.101.238 | no | unknown |
| 2026-04-08 03:31:01 | login_failure | Frankfurt | 185.220.101.238 | no | unknown |
| … | _18 further attempts in between_ | | | |
| 2026-04-08 04:01:59 | login_failure | Frankfurt | 185.220.101.238 | no | unknown |
| 2026-04-08 04:02:04 | login_failure | Frankfurt | 185.220.101.238 | no | unknown |
| 2026-04-08 04:02:18 | login_failure | Frankfurt | 185.220.101.238 | no | unknown |
| 2026-04-08 04:02:37 | login_failure | Frankfurt | 185.220.101.238 | no | unknown |
| 2026-04-08 04:02:48 | login_failure | Frankfurt | 185.220.101.238 | no | unknown |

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
