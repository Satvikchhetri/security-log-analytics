# AL-018 — Brute force (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** 93 failed logins for user_036 from 185.244.72.135 (Amsterdam) followed by a success from the same IP.

| Field | Value |
|---|---|
| Alert | AL-018 |
| Detection | Brute force |
| Severity | critical |
| User | user_036 (Sales, normally in Delhi, device LT-0036) |
| First seen | 2026-03-11 03:42:01 IST |
| Last seen | 2026-03-11 03:53:56 IST |
| Duration | 0 days 00:11:55 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Source Ip | 185.244.72.135 |
| City | Amsterdam |
| Failed Attempts | 93 |
| Window Minutes | 11.9 |
| Rules Fired | >=10 failures in 10 min, >=25 failures in 360 min |
| Success From Same Ip | True |
| Devices | unknown |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-11 03:42:01 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:08 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:11 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:23 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:24 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| … | _84 further attempts in between_ | | | |
| 2026-03-11 03:53:25 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:53:44 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:53:51 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:53:56 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:57:56 | login_success | Amsterdam | 185.244.72.135 | no | unknown |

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
