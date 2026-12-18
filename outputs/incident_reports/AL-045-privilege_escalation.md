# AL-045 — Privilege escalation (critical)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_024 added user_226 to Cloud Global Admins: no change ticket, off hours (02:48).

| Field | Value |
|---|---|
| Alert | AL-045 |
| Detection | Privilege escalation |
| Severity | critical |
| User | user_226 (Sales, normally in Delhi, device LT-0226) |
| First seen | 2026-03-23 02:48:26 IST |
| Last seen | 2026-03-23 02:53:26 IST |
| Duration | 0 days 00:05:00 |

Work this before the rest of the queue; the evidence suggests access was gained or data left, not merely that someone tried.

## Evidence the rule used

| Signal | Value |
|---|---|
| Actor | user_024 |
| Group | Cloud Global Admins |
| Ticket Id | None |
| Reasons | no change ticket, off hours (02:48) |
| Actor Department | IT |

## Timeline

| Time (IST) | Actor | Target | Group | Ticket |
|---|---|---|---|---|
| 2026-03-23 02:48 | user_024 | user_226 | Cloud Global Admins | — |
| 2026-03-23 17:18 | user_024 | user_158 | Engineering Repo Read | CHG-41412 |
| 2026-03-24 11:13 | user_024 | user_104 | Finance Shared Drive | CHG-11589 |
| 2026-03-24 13:03 | user_024 | user_157 | Finance Shared Drive | CHG-76384 |
| 2026-03-24 16:43 | user_024 | user_140 | Finance Shared Drive | CHG-22746 |
| 2026-03-25 10:29 | user_247 | user_226 | Sales CRM Users | CHG-92438 |
| 2026-03-25 11:16 | user_024 | user_153 | Support Ticket Agents | CHG-89121 |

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
