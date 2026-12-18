# AL-022 — Impossible travel (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_035 logged in from Bengaluru and Singapore (3,164 km apart) implying 1,531 km/h.

| Field | Value |
|---|---|
| Alert | AL-022 |
| Detection | Impossible travel |
| Severity | high |
| User | user_035 (Engineering, normally in Bengaluru, device LT-0035) |
| First seen | 2026-03-11 09:58:17 IST |
| Last seen | 2026-03-11 15:54:07 IST |
| Duration | 0 days 05:55:50 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Bengaluru |
| To City | Singapore |
| Distance Km | 3164 |
| Implied Speed Kmh | 1531 |
| Gap Minutes | 124 |
| From Ip | 103.36.84.53 |
| To Ip | 128.106.44.71 |
| Mfa On Second Login | False |
| Device On Second Login | unknown |
| Impossible Legs | 2 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-11 09:55:17 | login_failure | Bengaluru | 103.36.84.53 | no | LT-0035 |
| 2026-03-11 09:58:17 | login_success | Bengaluru | 103.36.84.53 | yes | LT-0035 |
| 2026-03-11 12:02:15 | login_success | Singapore | 128.106.44.71 | no | unknown |
| 2026-03-11 15:54:07 | login_success | Bengaluru | 103.36.84.53 | no | LT-0035 |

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
