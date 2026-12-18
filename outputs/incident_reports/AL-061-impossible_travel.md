# AL-061 — Impossible travel (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_116 logged in from Delhi and Amsterdam (6,357 km apart) implying 4,574 km/h.

| Field | Value |
|---|---|
| Alert | AL-061 |
| Detection | Impossible travel |
| Severity | high |
| User | user_116 (Operations, normally in Delhi, device LT-0116) |
| First seen | 2026-03-31 13:39:29 IST |
| Last seen | 2026-03-31 16:49:03 IST |
| Duration | 0 days 03:09:34 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Delhi |
| To City | Amsterdam |
| Distance Km | 6357 |
| Implied Speed Kmh | 4574 |
| Gap Minutes | 83 |
| From Ip | 103.21.58.228 |
| To Ip | 185.244.72.176 |
| Mfa On Second Login | False |
| Device On Second Login | unknown |
| Impossible Legs | 2 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-31 13:39:29 | login_success | Delhi | 103.21.58.228 | yes | LT-0116 |
| 2026-03-31 15:02:53 | login_success | Amsterdam | 185.244.72.176 | no | unknown |
| 2026-03-31 16:49:03 | login_success | Delhi | 103.21.58.228 | yes | LT-0116 |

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
