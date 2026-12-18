# AL-017 — Impossible travel (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_182 logged in from Frankfurt and Ahmedabad (6,223 km apart) implying 992 km/h.

| Field | Value |
|---|---|
| Alert | AL-017 |
| Detection | Impossible travel |
| Severity | medium |
| User | user_182 (Sales, normally in Ahmedabad, device LT-0182) |
| First seen | 2026-03-11 02:30:11 IST |
| Last seen | 2026-03-11 08:46:24 IST |
| Duration | 0 days 06:16:13 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Frankfurt |
| To City | Ahmedabad |
| Distance Km | 6223 |
| Implied Speed Kmh | 992 |
| Gap Minutes | 376 |
| From Ip | 185.220.101.94 |
| To Ip | 103.63.8.105 |
| Mfa On Second Login | True |
| Device On Second Login | LT-0182 |
| Impossible Legs | 1 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-11 02:14:49 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:14:50 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:14:54 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:15:07 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:15:10 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:15:11 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:15:17 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:15:33 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:15:40 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:15:49 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:16:12 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:16:13 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:16:22 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:16:23 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:16:51 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:16:53 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:17:07 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:17:09 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:17:12 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:17:15 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:17:19 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:18:20 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:18:29 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:18:31 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:18:36 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:18:48 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:18:53 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:18:56 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:18:57 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:19:03 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:19:29 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:19:37 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:19:59 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:20:02 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:20:20 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:20:54 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:21:34 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:21:54 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:21:57 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:22:00 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:22:18 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:22:25 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:22:28 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:22:32 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:22:49 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:22:55 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:23:00 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:23:07 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:23:15 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:23:41 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:23:45 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:23:49 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:24:00 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:24:16 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:24:18 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:24:26 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:24:28 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:24:40 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:24:41 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:24:43 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:25:06 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:25:07 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:25:08 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:25:44 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:25:47 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:25:48 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:25:53 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:26:08 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:26:11 | login_failure | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 02:30:11 | login_success | Frankfurt | 185.220.101.94 | no | unknown |
| 2026-03-11 08:46:24 | login_success | Ahmedabad | 103.63.8.105 | yes | LT-0182 |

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
