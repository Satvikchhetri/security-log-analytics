# AL-033 — Privilege escalation (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_057 added user_141 to Server Operators: no change ticket.

| Field | Value |
|---|---|
| Alert | AL-033 |
| Detection | Privilege escalation |
| Severity | high |
| User | user_141 (Support, normally in Delhi, device LT-0141) |
| First seen | 2026-03-16 16:12:38 IST |
| Last seen | 2026-03-16 16:17:38 IST |
| Duration | 0 days 00:05:00 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Actor | user_057 |
| Group | Server Operators |
| Ticket Id | None |
| Reasons | no change ticket |
| Actor Department | IT |

## Timeline

| Time (IST) | Actor | Target | Group | Ticket |
|---|---|---|---|---|
| 2026-03-16 16:09 | user_057 | user_234 | Engineering Repo Read | CHG-58031 |
| 2026-03-16 16:12 | user_057 | user_141 | Server Operators | — |
| 2026-03-17 16:09 | user_057 | user_050 | Engineering Repo Read | CHG-90969 |
| 2026-03-18 10:46 | user_057 | user_186 | Marketing Assets | CHG-95576 |
| 2026-03-18 15:08 | user_206 | user_141 | Support Ticket Agents | CHG-62322 |
| 2026-03-18 16:02 | user_057 | user_204 | Support Ticket Agents | CHG-93015 |
| 2026-03-18 17:35 | user_057 | user_274 | Print Operators | CHG-92185 |
| 2026-03-19 13:36 | user_057 | user_279 | Print Operators | CHG-19766 |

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
