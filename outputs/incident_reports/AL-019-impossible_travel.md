# AL-019 — Impossible travel (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_036 logged in from Amsterdam and Delhi (6,357 km apart) implying 985 km/h.

| Field | Value |
|---|---|
| Alert | AL-019 |
| Detection | Impossible travel |
| Severity | medium |
| User | user_036 (Sales, normally in Delhi, device LT-0036) |
| First seen | 2026-03-11 03:57:56 IST |
| Last seen | 2026-03-11 10:25:01 IST |
| Duration | 0 days 06:27:05 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Amsterdam |
| To City | Delhi |
| Distance Km | 6357 |
| Implied Speed Kmh | 985 |
| Gap Minutes | 387 |
| From Ip | 185.244.72.135 |
| To Ip | 103.21.58.128 |
| Mfa On Second Login | True |
| Device On Second Login | LT-0036 |
| Impossible Legs | 1 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-11 03:42:01 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:08 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:11 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:23 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:24 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:26 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:29 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:32 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:48 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:42:49 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:43:16 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:43:19 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:43:32 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:00 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:01 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:09 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:24 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:39 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:39 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:39 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:40 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:40 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:42 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:46 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:46 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:44:46 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:45:00 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:45:01 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:45:05 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:45:10 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:45:29 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:45:38 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:45:40 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:02 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:05 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:08 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:27 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:30 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:31 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:31 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:33 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:46 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:49 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:50 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:46:57 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:47:02 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:47:14 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:47:21 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:47:27 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:47:29 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:47:31 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:47:42 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:47:49 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:48:07 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:48:09 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:48:13 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:48:30 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:48:46 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:48:50 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:48:53 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:49:02 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:49:41 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:49:42 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:49:45 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:49:52 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:49:53 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:50:14 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:50:57 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:00 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:05 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:15 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:16 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:17 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:22 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:32 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:35 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:39 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:46 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:49 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:51:56 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:52:14 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:52:18 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:52:38 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:52:45 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:52:50 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:52:54 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:52:54 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:53:01 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:53:05 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:53:25 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:53:44 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:53:51 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:53:56 | login_failure | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 03:57:56 | login_success | Amsterdam | 185.244.72.135 | no | unknown |
| 2026-03-11 10:25:01 | login_success | Delhi | 103.21.58.128 | yes | LT-0036 |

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
