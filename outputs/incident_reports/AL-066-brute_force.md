# AL-066 — Brute force (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** 12 failed logins for user_241 from 103.48.22.160 (Pune) followed by a success from the same IP.

| Field | Value |
|---|---|
| Alert | AL-066 |
| Detection | Brute force |
| Severity | critical |
| User | user_241 (Sales, normally in Pune, device LT-0241) |
| First seen | 2026-04-02 08:34:00 IST |
| Last seen | 2026-04-02 08:40:25 IST |
| Duration | 0 days 00:06:24 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Source Ip | 103.48.22.160 |
| City | Pune |
| Failed Attempts | 12 |
| Window Minutes | 6.4 |
| Rules Fired | >=10 failures in 10 min |
| Success From Same Ip | True |
| Devices | LT-0241 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-04-02 08:34:00 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:34:25 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:34:51 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:35:08 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:35:09 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:35:36 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:36:31 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:37:58 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:38:06 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:38:46 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:40:11 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:40:25 | login_failure | Pune | 103.48.22.160 | no | LT-0241 |
| 2026-04-02 08:46:25 | login_success | Pune | 103.48.22.160 | yes | LT-0241 |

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
