"""Triage report generator.

A detection that stops at a row in a CSV still leaves the analyst to rebuild
the story by hand, and that rebuilding is most of the triage time. This
module writes the first draft of the incident report instead: what fired,
who and what it touches, the evidence in time order, the innocent
explanations worth ruling out first, and the next actions.

It deliberately never reads the ground-truth labels. The reports in
``outputs/incident_reports/`` are exactly what an analyst would have seen,
including for alerts that later turned out to be false positives -- which is
why every report lists benign explanations rather than declaring a breach.
"""

from __future__ import annotations

import json
from datetime import timedelta
from pathlib import Path

import pandas as pd

from .evaluate import LABELS

PLAYBOOK = {
    "brute_force": {
        "benign": ["The user forgot a password after a reset or a holiday and "
                   "kept retrying from their own device.",
                   "A phone or mail client still holding an old password, "
                   "retrying in the background.",
                   "A shared service account whose secret was rotated."],
        "checks": ["Is the source IP one this user has ever logged in from?",
                   "Did any attempt succeed, and was MFA satisfied?",
                   "Are other accounts being tried from the same IP (spraying)?",
                   "What did the account touch in the two hours after the burst?"],
        "actions": ["Force a password reset and revoke refresh tokens if any "
                    "attempt succeeded.",
                    "Block or rate-limit the source IP at the identity provider.",
                    "Confirm MFA enrolment and check for newly added factors.",
                    "Hunt the same IP and user-agent across all accounts for 30 days."],
    },
    "impossible_travel": {
        "benign": ["Corporate VPN or ZTNA egress in another country, especially "
                   "a newly added gateway range.",
                   "Mobile carrier NAT or IP geolocation error.",
                   "A colleague or assistant using the account (a policy problem, "
                   "but a different one)."],
        "checks": ["Does the second IP belong to a known VPN or proxy range?",
                   "Was MFA passed, and is the device recognised?",
                   "Does the user have approved travel on those dates?",
                   "What was accessed from the unfamiliar location?"],
        "actions": ["Contact the user on a known channel before disabling anything.",
                    "Revoke sessions and reset the password if the user doesn't "
                    "recognise the login.",
                    "If it's VPN egress, add the range to the allowlist with an "
                    "owner and an expiry date — don't just mute the rule.",
                    "Review mailbox rules, forwarding and token grants."],
    },
    "privilege_escalation": {
        "benign": ["Emergency access during an outage, with the ticket filed "
                   "afterwards.",
                   "A joiner/mover change processed under a parent ticket that "
                   "didn't carry through to the audit log."],
        "checks": ["Does a change ticket exist, and does it name this user and group?",
                   "Was the actor themselves logged in normally at that time?",
                   "What has the target done with the new privilege since?",
                   "Is this group part of the target's role at all?"],
        "actions": ["Remove the membership first and argue about it second if "
                    "no ticket surfaces quickly.",
                    "Review the actor's session for compromise, not just the target.",
                    "Audit every grant by the same actor in the last 30 days.",
                    "Move standing privilege to just-in-time elevation where possible."],
    },
    "beaconing": {
        "benign": ["A newly rolled-out application's heartbeat or telemetry.",
                   "Software update, backup or monitoring agent checking in.",
                   "A browser tab left open on a dashboard that auto-refreshes."],
        "checks": ["Who registered the domain, and how recently?",
                   "How many other hosts contact it? One host is far more "
                   "interesting than two hundred.",
                   "Which process makes the request, and who signed it?",
                   "Do payload sizes vary in a way that suggests tasking?"],
        "actions": ["Isolate the host if the domain is uncategorised and unique "
                    "to it; preserve memory before reimaging.",
                    "Block the domain at the proxy and hunt it across all users.",
                    "Pull the process tree and persistence mechanisms for the host.",
                    "If it's legitimate telemetry, allowlist the domain with the "
                    "application owner recorded."],
    },
    "data_exfiltration": {
        "benign": ["A client deliverable, audit pack, campaign video or backup "
                   "verification.",
                   "A migration or sync client catching up after leave.",
                   "Legal discovery or regulator submission."],
        "checks": ["What is the destination, and has this user sent anything "
                   "there before?",
                   "Does the volume match a known project, and can the manager "
                   "confirm it?",
                   "Was the data staged first — archives created, shares browsed?",
                   "Is the user leaving, or on a performance plan? (Ask HR "
                   "through the proper channel.)"],
        "actions": ["Preserve proxy, DLP and file-access logs before retention eats them.",
                    "Suspend the destination and the session if the user can't "
                    "explain it.",
                    "Scope what left: file names, classification, and whether "
                    "personal data is involved.",
                    "Involve legal/privacy early if regulated data may be in scope."],
    },
}

SEVERITY_NOTE = {
    "critical": "Work this before the rest of the queue; the evidence suggests "
                "access was gained or data left, not merely that someone tried.",
    "high": "Same-shift triage. The signal is strong, but an innocent "
            "explanation is still plausible.",
    "medium": "Queue it behind critical and high alerts, and close it with a "
              "written reason rather than silently.",
}


def _timeline(alert, data, limit=14):
    """Relevant raw events around the alert, trimmed for a readable report."""
    ev = json.loads(alert.evidence)
    user, kind = alert.user_id, alert.type
    lo, hi = alert.start - timedelta(hours=2), alert.end + timedelta(hours=2)
    lines = []
    if kind in ("brute_force", "impossible_travel"):
        rows = data["auth"][(data["auth"].user_id == user)
                            & data["auth"].timestamp.between(lo, hi)]
        if kind == "brute_force" and len(rows) > limit:
            head, tail = rows.head(5), rows.tail(5)
            skipped = len(rows) - 10
            rows = pd.concat([head, tail])
            marker = f"| … | _{skipped} further attempts in between_ | | | |"
        else:
            marker = None
        lines.append("| Time (IST) | Event | City | Source IP | MFA | Device |")
        lines.append("|---|---|---|---|---|---|")
        for i, r in enumerate(rows.itertuples()):
            if marker and i == 5:
                lines.append(marker)
            lines.append(f"| {r.timestamp:%Y-%m-%d %H:%M:%S} | {r.event} | {r.city} "
                         f"| {r.source_ip} | {'yes' if r.mfa_used else 'no'} | {r.device_id} |")
    elif kind == "privilege_escalation":
        rows = data["admin"][((data["admin"].target_user == user)
                              | (data["admin"].actor_id == ev.get("actor")))
                             & data["admin"].timestamp.between(lo - timedelta(days=3),
                                                               hi + timedelta(days=3))]
        lines.append("| Time (IST) | Actor | Target | Group | Ticket |")
        lines.append("|---|---|---|---|---|")
        for r in rows.head(limit).itertuples():
            lines.append(f"| {r.timestamp:%Y-%m-%d %H:%M} | {r.actor_id} | "
                         f"{r.target_user} | {r.group_name} | {r.ticket_id or '—'} |")
    else:
        domain = ev.get("domain") or ev.get("top_destination")
        rows = data["proxy"][(data["proxy"].user_id == user)
                             & (data["proxy"].domain == domain)
                             & data["proxy"].timestamp.between(lo, hi)]
        shown = rows if len(rows) <= limit else pd.concat([rows.head(7), rows.tail(4)])
        lines.append("| Time (IST) | Domain | Method | Bytes out | Bytes in | Status |")
        lines.append("|---|---|---|---:|---:|---|")
        for i, r in enumerate(shown.itertuples()):
            if len(rows) > limit and i == 7:
                lines.append(f"| … | _{len(rows)-11} further requests to the same domain_ | | | | |")
            lines.append(f"| {r.timestamp:%Y-%m-%d %H:%M:%S} | {r.domain} | {r.method} "
                         f"| {r.bytes_out:,} | {r.bytes_in:,} | {r.status_code} |")
    return "\n".join(lines)


def render(alert, data):
    ev = json.loads(alert.evidence)
    users = data["users"].set_index("user_id")
    u = users.loc[alert.user_id]
    play = PLAYBOOK[alert.type]
    duration = (alert.end - alert.start).round("s")
    evidence = "\n".join(
        f"| {k.replace('_', ' ').title()} | {', '.join(map(str, v)) if isinstance(v, list) else v} |"
        for k, v in ev.items())
    bullets = lambda items: "\n".join(f"- {i}" for i in items)
    numbered = lambda items: "\n".join(f"{n}. {i}" for n, i in enumerate(items, 1))
    return f"""# {alert.alert_id} — {LABELS[alert.type]} ({alert.severity})

> Auto-generated triage draft from simulated logs. It states what the logs
> show and what to check next; it does not conclude that a compromise
> occurred, because that judgement needs the checks below.

**Summary.** {alert.summary}.

| Field | Value |
|---|---|
| Alert | {alert.alert_id} |
| Detection | {LABELS[alert.type]} |
| Severity | {alert.severity} |
| User | {alert.user_id} ({u.department}, normally in {u.home_city}, device {u.device_id}) |
| First seen | {alert.start:%Y-%m-%d %H:%M:%S} IST |
| Last seen | {alert.end:%Y-%m-%d %H:%M:%S} IST |
| Duration | {duration} |

{SEVERITY_NOTE[alert.severity]}

## Evidence the rule used

| Signal | Value |
|---|---|
{evidence}

## Timeline

{_timeline(alert, data)}

## Innocent explanations to rule out first

{bullets(play['benign'])}

## Triage checks

{numbered(play['checks'])}

## Recommended actions if it holds up

{numbered(play['actions'])}

## Analyst disposition

- [ ] True positive — incident opened:
- [ ] Benign true positive — real activity, authorised:
- [ ] False positive — rule or data problem, tuning note:
- Analyst / date / time to triage:
"""


def write_reports(alerts, data, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.md"):
        old.unlink()
    index = ["# Generated triage reports", "",
             f"One draft per alert ({len(alerts)} alerts). The generator never "
             "reads the ground-truth labels, so false positives get the same "
             "serious report as real incidents — which is the point: an "
             "analyst doesn't know which is which yet.", "",
             "| Alert | Severity | Type | User | First seen | Summary |",
             "|---|---|---|---|---|---|"]
    for _, a in alerts.iterrows():
        name = f"{a.alert_id}-{a.type}.md"
        (out / name).write_text(render(a, data))
        index.append(f"| [{a.alert_id}]({name}) | {a.severity} | {LABELS[a.type]} "
                     f"| {a.user_id} | {a.start:%Y-%m-%d %H:%M} | {a.summary} |")
    (out / "INDEX.md").write_text("\n".join(index) + "\n")
    return len(alerts)
