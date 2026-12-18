# AL-007 — Impossible travel (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_086 logged in from Bengaluru and Frankfurt (7,406 km apart) implying 5,696 km/h.

| Field | Value |
|---|---|
| Alert | AL-007 |
| Detection | Impossible travel |
| Severity | high |
| User | user_086 (Engineering, normally in Bengaluru, device LT-0086) |
| First seen | 2026-03-06 16:22:46 IST |
| Last seen | 2026-03-06 17:40:46 IST |
| Duration | 0 days 01:18:00 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Bengaluru |
| To City | Frankfurt |
| Distance Km | 7406 |
| Implied Speed Kmh | 5696 |
| Gap Minutes | 78 |
| From Ip | 103.36.84.73 |
| To Ip | 185.220.101.90 |
| Mfa On Second Login | False |
| Device On Second Login | unknown |
| Impossible Legs | 1 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-06 16:22:46 | login_success | Bengaluru | 103.36.84.73 | yes | LT-0086 |
| 2026-03-06 17:40:46 | login_success | Frankfurt | 185.220.101.90 | no | unknown |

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
