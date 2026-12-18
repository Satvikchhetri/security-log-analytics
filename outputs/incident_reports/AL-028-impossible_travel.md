# AL-028 — Impossible travel (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_001 logged in from Bengaluru and Singapore (3,164 km apart) implying 2,471 km/h.

| Field | Value |
|---|---|
| Alert | AL-028 |
| Detection | Impossible travel |
| Severity | medium |
| User | user_001 (IT, normally in Bengaluru, device LT-0001) |
| First seen | 2026-03-12 10:24:34 IST |
| Last seen | 2026-03-12 14:36:06 IST |
| Duration | 0 days 04:11:32 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Bengaluru |
| To City | Singapore |
| Distance Km | 3164 |
| Implied Speed Kmh | 2471 |
| Gap Minutes | 77 |
| From Ip | 103.36.84.58 |
| To Ip | 128.106.44.210 |
| Mfa On Second Login | True |
| Device On Second Login | LT-0001 |
| Impossible Legs | 2 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-12 10:24:34 | login_success | Bengaluru | 103.36.84.58 | yes | LT-0001 |
| 2026-03-12 11:41:24 | login_success | Singapore | 128.106.44.210 | yes | LT-0001 |
| 2026-03-12 14:36:06 | login_success | Bengaluru | 103.36.84.58 | yes | LT-0001 |
| 2026-03-12 16:19:22 | login_failure | Bengaluru | 103.36.84.58 | no | LT-0001 |
| 2026-03-12 16:20:22 | login_failure | Bengaluru | 103.36.84.58 | no | LT-0001 |
| 2026-03-12 16:21:22 | login_failure | Bengaluru | 103.36.84.58 | no | LT-0001 |
| 2026-03-12 16:22:22 | login_success | Bengaluru | 103.36.84.58 | yes | LT-0001 |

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
