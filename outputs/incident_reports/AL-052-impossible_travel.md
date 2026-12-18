# AL-052 — Impossible travel (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_291 logged in from Mumbai and Singapore (3,904 km apart) implying 3,528 km/h.

| Field | Value |
|---|---|
| Alert | AL-052 |
| Detection | Impossible travel |
| Severity | medium |
| User | user_291 (Engineering, normally in Mumbai, device LT-0291) |
| First seen | 2026-03-26 17:14:58 IST |
| Last seen | 2026-03-26 18:21:22 IST |
| Duration | 0 days 01:06:24 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Mumbai |
| To City | Singapore |
| Distance Km | 3904 |
| Implied Speed Kmh | 3528 |
| Gap Minutes | 66 |
| From Ip | 103.27.9.229 |
| To Ip | 128.106.44.206 |
| Mfa On Second Login | True |
| Device On Second Login | LT-0291 |
| Impossible Legs | 1 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-26 17:14:58 | login_success | Mumbai | 103.27.9.229 | yes | LT-0291 |
| 2026-03-26 18:21:22 | login_success | Singapore | 128.106.44.206 | yes | LT-0291 |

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
