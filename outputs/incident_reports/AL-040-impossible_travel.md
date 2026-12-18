# AL-040 — Impossible travel (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_215 logged in from London and Ahmedabad (6,844 km apart) implying 1,753 km/h.

| Field | Value |
|---|---|
| Alert | AL-040 |
| Detection | Impossible travel |
| Severity | medium |
| User | user_215 (Sales, normally in Ahmedabad, device LT-0215) |
| First seen | 2026-03-20 04:33:19 IST |
| Last seen | 2026-03-20 08:27:38 IST |
| Duration | 0 days 03:54:19 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | London |
| To City | Ahmedabad |
| Distance Km | 6844 |
| Implied Speed Kmh | 1753 |
| Gap Minutes | 234 |
| From Ip | 185.86.151.69 |
| To Ip | 103.63.8.242 |
| Mfa On Second Login | True |
| Device On Second Login | LT-0215 |
| Impossible Legs | 1 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-20 03:50:49 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 03:50:54 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 03:51:25 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 03:55:47 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 03:55:59 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 03:59:39 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:00:00 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:02:25 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:03:20 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:04:21 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:05:01 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:05:37 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:05:54 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:06:26 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:06:39 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:07:29 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:08:21 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:08:35 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:09:55 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:14:35 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:14:50 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:15:48 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:16:30 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:17:16 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:18:26 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:19:34 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:21:01 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:21:05 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:21:20 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:22:08 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:22:38 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:23:27 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:24:36 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:25:08 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:28:38 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:29:10 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:29:19 | login_failure | London | 185.86.151.69 | no | unknown |
| 2026-03-20 04:33:19 | login_success | London | 185.86.151.69 | no | unknown |
| 2026-03-20 08:27:38 | login_success | Ahmedabad | 103.63.8.242 | yes | LT-0215 |

## Innocent explanations to rule out first

- Corporate VPN or ZTNA egress in another country, especially a newly added gateway range.
- Mobile carrier NAT or IP geolocation error.
- A colleague or assistant using the account (a policy problem, but a different one).

## Triage checks

1. Does the second IP belong to a known VPN or proxy range?
2. Was MFA passed, and is the device recognised?
3. Does the user have approved travel on those dates?
4. What was accessed from the unfamiliar location?

## Recommended actions if it holds up

1. Contact the user on a known channel before disabling anything.
2. Revoke sessions and reset the password if the user doesn't recognise the login.
3. If it's VPN egress, add the range to the allowlist with an owner and an expiry date — don't just mute the rule.
4. Review mailbox rules, forwarding and token grants.

## Analyst disposition

- [ ] True positive — incident opened:
- [ ] Benign true positive — real activity, authorised:
- [ ] False positive — rule or data problem, tuning note:
- Analyst / date / time to triage:
