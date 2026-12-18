# AL-050 — Privilege escalation (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_195 added user_155 to Cloud Global Admins: no change ticket.

| Field | Value |
|---|---|
| Alert | AL-050 |
| Detection | Privilege escalation |
| Severity | high |
| User | user_155 (Engineering, normally in Mumbai, device LT-0155) |
| First seen | 2026-03-26 12:23:28 IST |
| Last seen | 2026-03-26 12:28:28 IST |
| Duration | 0 days 00:05:00 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Actor | user_195 |
| Group | Cloud Global Admins |
| Ticket Id | None |
| Reasons | no change ticket |
| Actor Department | IT |

## Timeline

| Time (IST) | Actor | Target | Group | Ticket |
|---|---|---|---|---|
| 2026-03-23 11:06 | user_195 | user_167 | HR Portal Viewers | CHG-83088 |
| 2026-03-23 13:27 | user_195 | user_235 | Finance Shared Drive | CHG-91060 |
| 2026-03-25 09:14 | user_195 | user_101 | VPN Users | CHG-49754 |
| 2026-03-25 10:08 | user_195 | user_206 | Marketing Assets | CHG-48718 |
| 2026-03-25 14:36 | user_195 | user_238 | Print Operators | CHG-75465 |
| 2026-03-25 16:12 | user_195 | user_208 | Print Operators | CHG-72737 |
| 2026-03-26 10:41 | user_195 | user_244 | Print Operators | CHG-25096 |
| 2026-03-26 12:23 | user_195 | user_155 | Cloud Global Admins | — |
| 2026-03-26 15:04 | user_195 | user_245 | VPN Users | CHG-60801 |

## Innocent explanations to rule out first

- Emergency access during an outage, with the ticket filed afterwards.
- A joiner/mover change processed under a parent ticket that didn't carry through to the audit log.

## Triage checks

1. Does a change ticket exist, and does it name this user and group?
2. Was the actor themselves logged in normally at that time?
3. What has the target done with the new privilege since?
4. Is this group part of the target's role at all?

## Recommended actions if it holds up

1. Remove the membership first and argue about it second if no ticket surfaces quickly.
2. Review the actor's session for compromise, not just the target.
3. Audit every grant by the same actor in the last 30 days.
4. Move standing privilege to just-in-time elevation where possible.

## Analyst disposition

- [ ] True positive — incident opened:
- [ ] Benign true positive — real activity, authorised:
- [ ] False positive — rule or data problem, tuning note:
- Analyst / date / time to triage:
