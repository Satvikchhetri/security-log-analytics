# AL-037 — Impossible travel (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_014 logged in from Pune and Singapore (3,784 km apart) implying 2,402 km/h.

| Field | Value |
|---|---|
| Alert | AL-037 |
| Detection | Impossible travel |
| Severity | medium |
| User | user_014 (Sales, normally in Pune, device LT-0014) |
| First seen | 2026-03-18 10:14:12 IST |
| Last seen | 2026-03-18 14:41:37 IST |
| Duration | 0 days 04:27:25 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Pune |
| To City | Singapore |
| Distance Km | 3784 |
| Implied Speed Kmh | 2402 |
| Gap Minutes | 95 |
| From Ip | 103.48.22.102 |
| To Ip | 128.106.44.214 |
| Mfa On Second Login | True |
| Device On Second Login | LT-0014 |
| Impossible Legs | 2 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-18 10:11:12 | login_failure | Pune | 103.48.22.102 | no | LT-0014 |
| 2026-03-18 10:12:12 | login_failure | Pune | 103.48.22.102 | no | LT-0014 |
| 2026-03-18 10:14:12 | login_success | Pune | 103.48.22.102 | yes | LT-0014 |
| 2026-03-18 11:48:43 | login_success | Singapore | 128.106.44.214 | yes | LT-0014 |
| 2026-03-18 14:41:37 | login_success | Pune | 103.48.22.102 | yes | LT-0014 |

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
