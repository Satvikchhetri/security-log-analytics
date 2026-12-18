# AL-044 — Impossible travel (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_224 logged in from Hyderabad and Singapore (3,293 km apart) implying 4,666 km/h.

| Field | Value |
|---|---|
| Alert | AL-044 |
| Detection | Impossible travel |
| Severity | medium |
| User | user_224 (Support, normally in Hyderabad, device LT-0224) |
| First seen | 2026-03-20 13:30:41 IST |
| Last seen | 2026-03-20 14:13:02 IST |
| Duration | 0 days 00:42:21 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Hyderabad |
| To City | Singapore |
| Distance Km | 3293 |
| Implied Speed Kmh | 4666 |
| Gap Minutes | 42 |
| From Ip | 103.41.17.13 |
| To Ip | 128.106.44.204 |
| Mfa On Second Login | True |
| Device On Second Login | LT-0224 |
| Impossible Legs | 1 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-20 13:30:41 | login_success | Hyderabad | 103.41.17.13 | yes | LT-0224 |
| 2026-03-20 14:13:02 | login_success | Singapore | 128.106.44.204 | yes | LT-0224 |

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
