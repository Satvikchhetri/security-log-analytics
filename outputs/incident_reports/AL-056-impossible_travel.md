# AL-056 — Impossible travel (medium)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_160 logged in from Mumbai and Singapore (3,904 km apart) implying 3,333 km/h.

| Field | Value |
|---|---|
| Alert | AL-056 |
| Detection | Impossible travel |
| Severity | medium |
| User | user_160 (Support, normally in Mumbai, device LT-0160) |
| First seen | 2026-03-29 08:32:15 IST |
| Last seen | 2026-03-29 12:01:49 IST |
| Duration | 0 days 03:29:33 |

Queue it behind critical and high alerts, and close it with a written reason rather than silently.

## Evidence the rule used

| Signal | Value |
|---|---|
| From City | Mumbai |
| To City | Singapore |
| Distance Km | 3904 |
| Implied Speed Kmh | 3333 |
| Gap Minutes | 70 |
| From Ip | 103.27.9.150 |
| To Ip | 128.106.44.209 |
| Mfa On Second Login | True |
| Device On Second Login | LT-0160 |
| Impossible Legs | 2 |

## Timeline

| Time (IST) | Event | City | Source IP | MFA | Device |
|---|---|---|---|---|---|
| 2026-03-29 08:32:15 | login_success | Mumbai | 103.27.9.150 | yes | LT-0160 |
| 2026-03-29 09:42:33 | login_success | Singapore | 128.106.44.209 | yes | LT-0160 |
| 2026-03-29 12:01:49 | login_success | Mumbai | 103.27.9.150 | yes | LT-0160 |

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
