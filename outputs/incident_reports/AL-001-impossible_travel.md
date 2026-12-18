# AL-001 — Impossible travel (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_195 logged in from Bengaluru and Singapore (3,164 km apart) implying 1,939 km/h.

| Field | Value |
|---|---|
| Alert | AL-001 |
| Detection | Impossible travel |
| Severity | high |
| User | user_195 (IT, normally in Bengaluru, device LT-0195) |
| First seen | 2026-03-04 18:31:04 IST |
| Last seen | 2026-03-04 20:08:58 IST |
| Duration | 0 days 01:37:54 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Bengaluru |
| To City | Singapore |
| Distance Km | 3164 |
| Implied Speed Kmh | 1939 |
| Gap Minutes | 98 |
| From Ip | 103.36.84.151 |
| To Ip | 128.106.44.44 |
| Mfa On Second Login | False |
| Device On Second Login | unknown |
| Impossible Legs | 1 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-04 18:31:04 | login_success | Bengaluru | 103.36.84.151 | yes | LT-0195 |
| 2026-03-04 20:08:58 | login_success | Singapore | 128.106.44.44 | no | unknown |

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
