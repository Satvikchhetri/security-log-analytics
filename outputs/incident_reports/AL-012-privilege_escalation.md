# AL-012 — Privilege escalation (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_030 added user_068 to Server Operators: no change ticket, off hours (02:18).

| Field | Value |
|---|---|
| Alert | AL-012 |
| Detection | Privilege escalation |
| Severity | critical |
| User | user_068 (HR, normally in Hyderabad, device LT-0068) |
| First seen | 2026-03-10 02:18:36 IST |
| Last seen | 2026-03-10 02:23:36 IST |
| Duration | 0 days 00:05:00 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Actor | user_030 |
| Group | Server Operators |
| Ticket Id | None |
| Reasons | no change ticket, off hours (02:18) |
| Actor Department | IT |

## Timeline

| Time (IST) | Actor | Target | Group | Ticket |
|---|---|---|---|---|
| 2026-03-09 10:00 | user_030 | user_045 | Marketing Assets | CHG-93078 |
| 2026-03-10 02:18 | user_030 | user_068 | Server Operators | — |
| 2026-03-10 15:29 | user_030 | user_212 | Print Operators | CHG-72362 |
| 2026-03-11 10:25 | user_030 | user_034 | HR Portal Viewers | CHG-60794 |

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
