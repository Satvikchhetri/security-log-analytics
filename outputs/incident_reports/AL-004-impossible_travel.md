# AL-004 — Impossible travel (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_016 logged in from Chennai and Frankfurt (7,587 km apart) implying 7,014 km/h.

| Field | Value |
|---|---|
| Alert | AL-004 |
| Detection | Impossible travel |
| Severity | high |
| User | user_016 (Operations, normally in Chennai, device LT-0016) |
| First seen | 2026-03-05 13:11:26 IST |
| Last seen | 2026-03-05 16:09:16 IST |
| Duration | 0 days 02:57:50 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Chennai |
| To City | Frankfurt |
| Distance Km | 7587 |
| Implied Speed Kmh | 7014 |
| Gap Minutes | 65 |
| From Ip | 103.52.31.169 |
| To Ip | 185.220.101.98 |
| Mfa On Second Login | False |
| Device On Second Login | unknown |
| Impossible Legs | 2 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-05 13:11:26 | login_success | Chennai | 103.52.31.169 | no | LT-0016 |
| 2026-03-05 14:16:20 | login_success | Frankfurt | 185.220.101.98 | no | unknown |
| 2026-03-05 16:09:16 | login_success | Chennai | 103.52.31.169 | yes | LT-0016 |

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
