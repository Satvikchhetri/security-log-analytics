# AL-054 — Impossible travel (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_092 logged in from London and Pune (7,306 km apart) implying 1,268 km/h.

| Field | Value |
|---|---|
| Alert | AL-054 |
| Detection | Impossible travel |
| Severity | medium |
| User | user_092 (Engineering, normally in Pune, device LT-0092) |
| First seen | 2026-03-27 04:16:08 IST |
| Last seen | 2026-03-27 10:01:52 IST |
| Duration | 0 days 05:45:44 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | London |
| To City | Pune |
| Distance Km | 7306 |
| Implied Speed Kmh | 1268 |
| Gap Minutes | 346 |
| From Ip | 185.86.151.226 |
| To Ip | 103.48.22.186 |
| Mfa On Second Login | True |
| Device On Second Login | LT-0092 |
| Impossible Legs | 1 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-27 04:00:17 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:00:18 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:00:51 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:00:56 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:00:57 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:24 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:27 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:33 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:34 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:34 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:35 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:36 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:37 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:40 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:42 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:45 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:46 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:01:58 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:02:01 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:02:09 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:02:26 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:02:29 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:02:31 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:02:39 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:02:44 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:02:49 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:02:57 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:02:57 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:03:09 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:03:10 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:03:11 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:03:15 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:03:15 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:03:29 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:03:31 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:03:59 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:03:59 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:04:01 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:04:02 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:04:17 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:04:23 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:04:48 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:04:57 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:05:03 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:05:05 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:05:07 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:05:14 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:05:18 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:05:39 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:05:41 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:05:58 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:06:01 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:06:13 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:06:24 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:06:36 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:07:01 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:07:14 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:07:17 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:07:27 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:07:40 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:07:43 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:07:47 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:06 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:06 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:09 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:12 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:18 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:22 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:23 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:30 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:33 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:35 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:37 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:41 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:42 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:56 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:08:59 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:09:01 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:09:08 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:09:13 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:09:28 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:09:48 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:10:00 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:10:28 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:10:32 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:12 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:14 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:16 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:18 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:25 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:32 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:35 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:36 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:37 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:37 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:41 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:43 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:50 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:11:58 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:12:03 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:12:08 | login_failure | London | 185.86.151.226 | no | unknown |
| 2026-03-27 04:16:08 | login_success | London | 185.86.151.226 | no | unknown |
| 2026-03-27 10:01:52 | login_success | Pune | 103.48.22.186 | yes | LT-0092 |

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
