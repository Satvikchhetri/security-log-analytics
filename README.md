# Security log analytics: five detections, scored against known ground truth

I spent January to July 2026 as a cybersecurity intern at iSOFT, triaging
Splunk logs and alerts and contributing to five incident response reports.
The thing that bothered me the whole time was a question nobody could answer
from the queue alone: **how good are these detections, really?** You can
count the alerts you closed as noise. You can't count the incidents that
never alerted at all.

This project builds a setting where that question has an answer. It simulates
45 days of authentication, web-proxy and admin-audit logs for 300 users,
injects 60 incidents across five attack types with the labels kept aside,
runs five rule-based detectors and an Isolation Forest that never see those
labels, and then grades everything honestly — including the misses.

**The short answer:** the rules caught 47 of 60 incidents (recall 0.78) at a
cost of 31 false positives (precision 0.60, F1 0.68). They caught every loud
and medium incident, 44 of 44, and only 3 of the 16 subtle ones. That split
is the whole story of rule-based detection, and it's why the unsupervised
layer earns its place: it flagged a day belonging to 9 of the 13 incidents
the rules missed entirely.

![Every injected incident, and whether the rules saw it](outputs/charts/01_incident_timeline.png)

## The data is simulated, and here's why

Real SOC logs are confidential — nothing in this repository comes from iSOFT
or any other employer, and no user, IP or domain here belongs to anyone.
Malicious domains use the reserved `.example` suffix so the dataset never
implicates a real one.

Confidentiality isn't the only reason, though. Real logs almost never come
with complete labels, so precision and recall aren't measurable on them;
you'd be grading a detector against the incidents somebody already knew
about. A seeded simulation gives you ground truth, which means a missed
incident stays visible instead of quietly disappearing from the denominator.

What simulation can't give you is realism for free, so the generator spends
most of its effort on the boring parts and the awkward parts:

| | |
|---|---|
| Period | 2 March – 15 April 2026 (45 days) |
| Users | 300 across 8 departments and 10 Indian cities, 11 of them IT admins |
| Authentication events | 28,691 (successes, failures, MFA, device, city, coordinates) |
| Web proxy requests | 203,343 (domain, category, method, bytes in/out) |
| Admin audit events | 485 (actor, target, group, change ticket) |
| Injected incidents | 60 — 12 each of brute force, impossible travel, privilege escalation, beaconing, data exfiltration |
| Benign anomalies | 47 — 18 legitimate trips, 7 password resets, 6 VPN egress logins, 6 bulk uploads, 5 emergency grants, 5 app-telemetry hosts |

The benign anomalies matter more than the attacks. A detector evaluated only
against attacks and quiet baseline traffic will look excellent and mean
nothing, because the hard part of a SOC queue isn't spotting 101 failed
logins from London — it's telling that apart from someone back from holiday
retrying an old password fourteen times.

Incidents also come in three difficulty tiers, because attackers do. Loud
means 101 failures in twelve minutes or 2.3 GB out in an evening. Subtle
means 24 attempts spread over eight IPs and thirty hours, a beacon with ±55%
jitter, 28 MB a day for four days, or a compromised IT admin who copies a
real-looking ticket number and works office hours.

## Results, exactly as measured

Thresholds were fixed from operational reasoning before scoring — lockout
neighbourhoods, commercial-flight speed, change-ticket discipline — and
never tuned against the labels. Tuning on your own test set is how projects
end up claiming 100%, and it's also how detections fail in production.

| Detection | Injected | Alerts | True + | False + | Missed | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Brute force | 12 | 14 | 10 | 4 | 2 | 0.714 | 0.833 | 0.769 |
| Impossible travel | 12 | 21 | 10 | 11 | 2 | 0.476 | 0.833 | 0.606 |
| Privilege escalation | 12 | 14 | 9 | 5 | 3 | 0.643 | 0.750 | 0.692 |
| Beaconing | 12 | 14 | 9 | 5 | 3 | 0.643 | 0.750 | 0.692 |
| Data exfiltration | 12 | 15 | 9 | 6 | 3 | 0.600 | 0.750 | 0.667 |
| **Overall** | **60** | **78** | **47** | **31** | **13** | **0.603** | **0.783** | **0.681** |

Matching is strict and one-to-one: type and user must agree and the time
windows must overlap, and a duplicate alert can't claim an incident that's
already counted. That's deliberate, because duplicate alerting is a real
cost an analyst pays.

![Detection quality by incident type](outputs/charts/02_detection_performance.png)
![The two ways a detector can be wrong](outputs/charts/03_confusion_by_type.png)

### Where the rules win, and where they stop

| Difficulty | Injected | Caught | Recall |
|---|---:|---:|---:|
| Loud | 25 | 25 | 1.000 |
| Medium | 19 | 19 | 1.000 |
| Subtle | 16 | 3 | 0.188 |

The three subtle catches are worth naming. Two were slow brute forces — 36
failures over three hours, never more than a handful in any ten minutes —
which only the wider six-hour window saw. The third was a login in Bengaluru
160 minutes after one in Hyderabad, far too slow to alert on the way out; the
rule caught it on the return leg, when the real user's next login came 34
minutes later and implied 879 km/h. Attackers control their own timing, but
they don't control the victim's.

Every miss is a threshold doing its job rather than a bug. The distributed
spray stays under any per-IP count. The ±55% jitter beacon has an interval
coefficient of variation well above 0.20. The low-and-slow exfiltration moves
112 MB in total and never crosses a 50 MB day. The compromised-admin grants
have a ticket, an IT actor and business hours, so in the audit log they are
indistinguishable from work. Lowering any of these thresholds to catch its
miss buys a specific, countable amount of noise, and
[`outputs/false_positive_analysis.md`](outputs/false_positive_analysis.md)
lists all thirteen misses beside all thirty-one false positives so that trade
is visible.

### False positives are a to-do list, not a score

| Cause | Alerts | What would actually fix it |
|---|---:|---|
| Bulk legitimate upload | 6 | Destination reputation and first-seen checks; volume can't tell an audit pack from a theft |
| New VPN egress in Singapore | 6 | Feed VPN ranges in as a lookup with an owner and expiry, rather than loosening the speed threshold |
| Emergency access grant | 5 | Retrospective ticket linking. The rule is arguably right to shout |
| App telemetry heartbeat | 5 | Prevalence: many hosts beaconing to one domain is software, one host is interesting |
| Secondary alert from a real brute force | 5 | Correlation, to merge it into the incident it belongs to |
| Password-reset morning | 4 | Device and IP familiarity — these all came from the user's own laptop |

That fifth row deserves a sentence, because it's the most instructive thing
in the project. Five of the eleven impossible-travel false positives aren't
noise at all: a brute force succeeded from abroad overnight, so the real
user's morning login created an impossible leg. Strict scoring counts them
against the travel rule, since the incident is already counted, but
operationally they're corroboration. Merge them through correlation and
overall precision goes from 0.603 to 0.644 without changing a single
threshold — a reminder that some detection quality lives in how alerts are
assembled into incidents, not in the rules themselves.

Severity also turned out to carry information. Of 27 critical alerts 20 were
real, and 23 of 31 high alerts were, while only 4 of 20 medium alerts were.
If a team had time for nothing else, working critical and high would get them
43 of the 47 detectable incidents.

## The unsupervised layer

An Isolation Forest ranks 9,647 user-days on 15 features — failed logins,
distinct cities, off-hours activity, unknown devices, log bytes out, requests
to a single domain, uncategorised and file-sharing requests, privilege grants
received — without ever seeing a label. I set `contamination=0.008` as a
triage budget rather than an accuracy knob: it's roughly the queue one person
could work through, and the interesting question is what's in it.

| | |
|---|---|
| User-days ranked | 9,647, of which 67 belong to a real incident |
| Flagged | 78 (41 real, 37 not) |
| Precision / recall / F1 | 0.526 / 0.612 / 0.566 |
| Precision at 25 / 50 / 100 | 0.72 / 0.60 / 0.43 |
| Incident days the rules missed but the model flagged | 12, covering 9 of the 13 missed incidents |

On its own the model is worse than the rules, and it should be — it doesn't
know what a change ticket is. Its value is that it fails differently. A user
who uploads 28 MB a day for four days never crosses a threshold, but that
user-day is still strange in several directions at once, and strangeness is
all the model measures. In a real queue I wouldn't alert on it; I'd use it to
rank a morning review list and to promote rule alerts that also look anomalous.

![What the Isolation Forest queue is worth](outputs/charts/06_isolation_forest_queue.png)

## Two detections up close

Beaconing is the cleanest idea here. People don't click at regular intervals
and malware often does, so one number — the coefficient of variation of the
gaps between requests — separates a 15-minute beacon (0.02) from the same
user's ordinary browsing that day (0.85).

![Beaconing looks like a metronome](outputs/charts/04_beaconing_example.png)

Exfiltration uses a per-user baseline built from the median and the median
absolute deviation, not the mean and standard deviation. That choice isn't
pedantry: a 2.3 GB day inflates its own mean and standard deviation enough to
partly hide inside them, while the median barely notices. The rule also
demands both size and surprise — at least 50 MB *and* at least eight times the
user's median day — so heavy legitimate users aren't punished for their
baseline and quiet users aren't flagged for sending two megabytes.

![One user's uploads for 45 days](outputs/charts/05_exfiltration_example.png)

## From alert to triage report

A row in a CSV still leaves the analyst to rebuild the story by hand, and in
my internship that rebuilding was most of the work. So the pipeline writes the
first draft itself: what fired, who and what it touches, the evidence the rule
used, the raw events in time order, the innocent explanations worth ruling out
first, triage checks, and recommended actions. There's one for every alert in
[`outputs/incident_reports/`](outputs/incident_reports/INDEX.md) — 78 of them,
including the false positives, because the generator never reads the labels and
an analyst doesn't know which is which yet.

Good ones to read first:

- [`AL-003`](outputs/incident_reports/AL-003-data_exfiltration.md) — 2,267 MB
  to personal cloud storage late at night, 4,290× the user's median day.
- [`AL-071`](outputs/incident_reports/AL-071-beaconing.md) — 54 POSTs every
  15 minutes to an uncategorised domain, interval CV 0.018.
- [`AL-053`](outputs/incident_reports/AL-053-brute_force.md) — 101 failed
  logins from London, then a success from the same IP.
- [`AL-009`](outputs/incident_reports/AL-009-data_exfiltration.md) — a
  critical alert for 1,429 MB that was actually a backup verification upload.
  This is what a false positive looks like from inside the queue, and it's why
  every report lists benign explanations before it lists actions.

Alert volume came to 78 alerts in 45 days, 1.7 a day for 300 users. I'd
rather report that alongside F1 than instead of it, since volume is what
decides whether a detection set survives contact with a real team — though
see the base-rate caveat below before reading much into it.

![Alert volume](outputs/charts/07_alert_volume.png)

## How the detectors work

| Detection | Logic | Threshold |
|---|---|---|
| Brute force | Sliding windows over failures per (user, source IP), overlapping windows merged into one incident, severity raised if the same IP later succeeds | ≥10 in 10 min, or ≥25 in 6 h |
| Impossible travel | Haversine distance and implied speed between consecutive successful logins, out-and-back legs collapsed | ≥400 km and ≥800 km/h |
| Privilege escalation | Sensitive group plus a broken control: no ticket, non-admin actor, self-grant, or off hours | Any one reason |
| Beaconing | Inter-arrival coefficient of variation per user, domain and day | ≥16 requests, CV ≤0.20, median gap 1–60 min |
| Data exfiltration | Daily bytes out against the user's own median and MAD | ≥50 MB, ≥8× median, robust z ≥6 |
| Anomaly ranking | Isolation Forest, 300 trees, over 15 user-day features | Top 0.8% |

[`docs/spl_equivalents.md`](docs/spl_equivalents.md) has the same five
detections as Splunk searches, with the lookups and prevalence checks this
project is missing. Those searches are written and reasoned through rather
than run against a Splunk instance, and the document says so.

## Running it

```bash
git clone https://github.com/Satvikchhetri/security-log-analytics.git
cd security-log-analytics
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_pipeline.py
```

That takes about 70 seconds and does everything: generate, detect, score,
chart, report. The seed is fixed, so you'll get the numbers on this page.
Generated logs land in `data/generated/` and stay out of git, since 33 MB of
CSV is a poor substitute for a seed.

```
security-log-analytics/
├── run_pipeline.py            # generate → detect → score → chart → report
├── src/
│   ├── generate_logs.py       # baseline behaviour, 60 incidents, 47 benign anomalies
│   ├── detect.py              # five rules with thresholds in one place, plus the forest
│   ├── evaluate.py            # strict one-to-one matching, precision/recall/F1
│   ├── charts.py              # seven figures, examples picked from true positives
│   └── report.py              # triage report generator and playbooks
├── docs/spl_equivalents.md    # the same detections in Splunk SPL
├── data/generated/            # created by the pipeline
└── outputs/
    ├── metrics.json           # every number in this README
    ├── detection_metrics.csv  # per-type precision, recall, F1
    ├── alerts_scored.csv      # all 78 alerts with verdicts and evidence
    ├── missed_incidents.csv   # the 13 that got away
    ├── false_positive_analysis.md
    ├── charts/                # seven PNGs
    └── incident_reports/      # 78 generated triage drafts plus an index
```

## Limitations I'd want a reviewer to hold me to

**The base rate is wildly unrealistic, and it flatters precision.** Sixty
incidents in 45 days among 300 users is an organisation under constant
attack. I did it because twelve incidents per type is already a small sample
to score, but in a real environment where perhaps one user-day in ten thousand
is malicious, the same false-positive rate would produce far worse precision.
Read recall as the more transferable number, and treat precision here as a
comparison between detectors rather than a prediction.

**I wrote both the attacks and the detectors.** Thresholds were fixed before
scoring and never tuned to the labels, which helps, but it doesn't remove the
basic circularity: the attacks are my idea of what attacks look like. A
stronger version would inject techniques from a public source such as MITRE
ATT&CK's Atomic Red Team, or have someone else write the generator.

**Simulated baseline traffic is tidier than real traffic.** No broken log
parsing, no clock skew, no missing fields, no NAT collapsing hundreds of users
behind one address, no service accounts with genuinely strange hours, and
proxy categories that are always right. Each of those is a known source of
production false positives that this dataset doesn't contain.

**Twelve incidents per type means wide uncertainty.** One incident either way
moves a per-type recall by eight percentage points, so the differences between
detectors here are indicative rather than statistically established. The
loud-versus-subtle split is the robust finding; the ranking of beaconing
against privilege escalation isn't.

**There's no endpoint telemetry.** Beaconing and exfiltration would both get
much easier with process trees, file access and DLP classification, and
privilege escalation needs the ITSM ticket joined in. I kept to three sources
so the project stayed finishable and the joins stayed honest.

**Nothing here is a product.** It's a batch pipeline over CSVs, not a
streaming detection with state, suppression windows and an on-call rota. The
SPL document is my best account of what scheduling these would involve.

## What I'd do next

1. Add the context lookups the false-positive analysis asks for — VPN ranges,
   device familiarity, domain prevalence — and re-score. I'd expect precision
   to move a lot more than any threshold change would move it.
2. Correlate alerts into incidents by user and time, so the five secondary
   travel alerts raise a brute-force incident's severity instead of counting
   against a rule.
3. Give the exfiltration and brute-force rules cumulative windows over seven
   days, which is the only way low-and-slow becomes visible without drowning
   the queue.
4. Validate the SPL searches against a Splunk instance with this dataset
   ingested, and compare the alert sets to Python's.
5. Score the Isolation Forest as a ranking layer over rule alerts, not only as
   a standalone queue, since that's how I'd actually deploy it.

---

*Satvik Kumar Chhetri — [github.com/Satvikchhetri](https://github.com/Satvikchhetri).
Simulated data throughout; no employer logs, users or incidents appear anywhere
in this project.*
