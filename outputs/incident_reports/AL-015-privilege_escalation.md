# AL-015 — Privilege escalation (high)

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** user_231 added user_130 to Server Operators: no change ticket.

| Field | Value |
|---|---|
| Alert | AL-015 |
| Detection | Privilege escalation |
| Severity | high |
| User | user_130 (Finance, normally in Delhi, device LT-0130) |
| First seen | 2026-03-10 15:20:34 IST |
| Last seen | 2026-03-10 15:25:34 IST |
| Duration | 0 days 00:05:00 |

Same-shift triage. The signal is strong, but an innocent explanation is still plausible.

## Evidence the rule used

| Signal | Value |
|---|---|
| Actor | user_231 |
| Group | Server Operators |
| Ticket Id | None |
| Reasons | no change ticket |
| Actor Department | IT |

## Timeline

| Time (IST) | Actor | Target | Group | Ticket |
|---|---|---|---|---|
| 2026-03-09 16:05 | user_231 | user_191 | Print Operators | CHG-91790 |
| 2026-03-09 17:25 | user_231 | user_100 | Engineering Repo Read | CHG-87505 |
| 2026-03-10 09:02 | user_231 | user_170 | Marketing Assets | CHG-86448 |
| 2026-03-10 12:09 | user_231 | user_027 | VPN Users | CHG-28890 |
| 2026-03-10 15:20 | user_231 | user_130 | Server Operators | — |
| 2026-03-10 16:27 | user_231 | user_034 | Backup Operators | CHG-49374 |
| 2026-03-11 10:46 | user_231 | user_226 | VPN Users | CHG-97184 |
| 2026-03-11 12:50 | user_231 | user_169 | Print Operators | CHG-51588 |
| 2026-03-11 15:42 | user_231 | user_077 | Engineering Repo Read | CHG-80220 |
| 2026-03-12 15:51 | user_231 | user_059 | Marketing Assets | CHG-88791 |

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
