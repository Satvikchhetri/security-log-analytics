# AL-023 — Privilege escalation (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_271 added user_021 to Cloud Global Admins: no change ticket.

| Field | Value |
|---|---|
| Alert | AL-023 |
| Detection | Privilege escalation |
| Severity | high |
| User | user_021 (Finance, normally in Kolkata, device LT-0021) |
| First seen | 2026-03-11 12:00:01 IST |
| Last seen | 2026-03-11 12:05:01 IST |
| Duration | 0 days 00:05:00 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Actor | user_271 |
| Group | Cloud Global Admins |
| Ticket Id | None |
| Reasons | no change ticket |
| Actor Department | IT |

## Timeline

| Time (IST) | Actor | Target | Group | Ticket |
|---|---|---|---|---|
| 2026-03-09 09:57 | user_271 | user_063 | Print Operators | CHG-77394 |
| 2026-03-10 09:16 | user_271 | user_243 | Sales CRM Users | CHG-29275 |
| 2026-03-10 13:42 | user_271 | user_138 | Finance Shared Drive | CHG-98166 |
| 2026-03-10 16:04 | user_271 | user_075 | Support Ticket Agents | CHG-92824 |
| 2026-03-10 16:13 | user_271 | user_099 | Engineering Repo Read | CHG-38528 |
| 2026-03-11 12:00 | user_271 | user_021 | Cloud Global Admins | — |
| 2026-03-11 12:34 | user_271 | user_258 | Support Ticket Agents | CHG-16142 |
| 2026-03-13 14:37 | user_271 | user_079 | Finance Shared Drive | CHG-68435 |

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
