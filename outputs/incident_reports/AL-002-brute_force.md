# AL-002 — Brute force (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** 14 failed logins for user_293 from 103.41.17.83 (Hyderabad) followed by a success from the same IP.

| Field | Value |
|---|---|
| Alert | AL-002 |
| Detection | Brute force |
| Severity | critical |
| User | user_293 (Support, normally in Hyderabad, device LT-0293) |
| First seen | 2026-03-05 09:56:41 IST |
| Last seen | 2026-03-05 10:03:05 IST |
| Duration | 0 days 00:06:24 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Source Ip | 103.41.17.83 |
| City | Hyderabad |
| Failed Attempts | 14 |
| Window Minutes | 6.4 |
| Rules Fired | >=10 failures in 10 min |
| Success From Same Ip | True |
| Devices | LT-0293 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-05 09:52:53 | login_success | Hyderabad | 103.41.17.83 | yes | LT-0293 |
| 2026-03-05 09:56:41 | login_failure | Hyderabad | 103.41.17.83 | no | LT-0293 |
| 2026-03-05 09:56:47 | login_failure | Hyderabad | 103.41.17.83 | no | LT-0293 |
| 2026-03-05 09:57:18 | login_failure | Hyderabad | 103.41.17.83 | no | LT-0293 |
| 2026-03-05 09:57:34 | login_failure | Hyderabad | 103.41.17.83 | no | LT-0293 |
| … | _6 further attempts in between_ | | | |
| 2026-03-05 10:00:36 | login_failure | Hyderabad | 103.41.17.83 | no | LT-0293 |
| 2026-03-05 10:00:59 | login_failure | Hyderabad | 103.41.17.83 | no | LT-0293 |
| 2026-03-05 10:02:22 | login_failure | Hyderabad | 103.41.17.83 | no | LT-0293 |
| 2026-03-05 10:03:05 | login_failure | Hyderabad | 103.41.17.83 | no | LT-0293 |
| 2026-03-05 10:09:05 | login_success | Hyderabad | 103.41.17.83 | yes | LT-0293 |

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
