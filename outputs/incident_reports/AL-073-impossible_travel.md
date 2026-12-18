# AL-073 — Impossible travel (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_235 logged in from London and Ahmedabad (6,844 km apart) implying 823 km/h.

| Field | Value |
|---|---|
| Alert | AL-073 |
| Detection | Impossible travel |
| Severity | medium |
| User | user_235 (Support, normally in Ahmedabad, device LT-0235) |
| First seen | 2026-04-07 01:16:20 IST |
| Last seen | 2026-04-07 09:35:13 IST |
| Duration | 0 days 08:18:53 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | London |
| To City | Ahmedabad |
| Distance Km | 6844 |
| Implied Speed Kmh | 823 |
| Gap Minutes | 499 |
| From Ip | 185.86.151.13 |
| To Ip | 103.63.8.92 |
| Mfa On Second Login | True |
| Device On Second Login | LT-0235 |
| Impossible Legs | 1 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-04-07 00:34:20 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:34:47 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:37:03 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:38:22 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:38:45 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:39:20 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:40:45 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:41:05 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:41:10 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:42:05 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:42:06 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:42:09 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:42:12 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:44:39 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:44:42 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:45:11 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:45:28 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:46:23 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:47:09 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:48:34 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:49:22 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:58:14 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:58:57 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 00:59:11 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 01:01:13 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 01:01:51 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 01:06:13 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 01:07:36 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 01:07:51 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 01:12:20 | login_failure | London | 185.86.151.13 | no | unknown |
| 2026-04-07 01:16:20 | login_success | London | 185.86.151.13 | no | unknown |
| 2026-04-07 09:35:13 | login_success | Ahmedabad | 103.63.8.92 | yes | LT-0235 |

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
