# AL-064 — Impossible travel (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_024 logged in from Delhi and Singapore (4,142 km apart) implying 2,685 km/h.

| Field | Value |
|---|---|
| Alert | AL-064 |
| Detection | Impossible travel |
| Severity | medium |
| User | user_024 (IT, normally in Delhi, device LT-0024) |
| First seen | 2026-04-01 09:30:30 IST |
| Last seen | 2026-04-01 11:03:03 IST |
| Duration | 0 days 01:32:33 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Delhi |
| To City | Singapore |
| Distance Km | 4142 |
| Implied Speed Kmh | 2685 |
| Gap Minutes | 93 |
| From Ip | 103.21.58.107 |
| To Ip | 128.106.44.209 |
| Mfa On Second Login | True |
| Device On Second Login | LT-0024 |
| Impossible Legs | 1 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-04-01 09:30:30 | login_success | Delhi | 103.21.58.107 | yes | LT-0024 |
| 2026-04-01 11:03:03 | login_success | Singapore | 128.106.44.209 | yes | LT-0024 |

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
