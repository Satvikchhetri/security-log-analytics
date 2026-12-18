# AL-059 — Privilege escalation (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_167 added user_214 to Enterprise Admins: no change ticket, off hours (02:20).

| Field | Value |
|---|---|
| Alert | AL-059 |
| Detection | Privilege escalation |
| Severity | critical |
| User | user_214 (Engineering, normally in Chennai, device LT-0214) |
| First seen | 2026-03-31 02:20:25 IST |
| Last seen | 2026-03-31 02:25:25 IST |
| Duration | 0 days 00:05:00 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Actor | user_167 |
| Group | Enterprise Admins |
| Ticket Id | None |
| Reasons | no change ticket, off hours (02:20) |
| Actor Department | IT |

## Timeline

| Time (IST) | Actor | Target | Group | Ticket |
|---|---|---|---|---|
| 2026-03-30 15:50 | user_167 | user_131 | Finance Shared Drive | CHG-18191 |
| 2026-03-31 02:20 | user_167 | user_214 | Enterprise Admins | — |
| 2026-03-31 11:36 | user_167 | user_171 | Server Operators | CHG-21001 |
| 2026-03-31 13:25 | user_167 | user_177 | Engineering Repo Read | CHG-84409 |
| 2026-03-31 15:59 | user_167 | user_215 | Marketing Assets | CHG-57976 |
| 2026-04-01 13:33 | user_167 | user_006 | HR Portal Viewers | CHG-39627 |
| 2026-04-02 14:59 | user_167 | user_228 | Marketing Assets | CHG-82938 |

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
