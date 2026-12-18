#!/usr/bin/env python3
"""End-to-end pipeline: generate -> detect -> score -> chart -> report.

    python run_pipeline.py

Everything is seeded, so a fresh clone reproduces the exact numbers in the
README. Generated logs land in ``data/generated/`` (git-ignored, because
they're ~30 MB of CSV that a seed reproduces perfectly well) and everything
worth reading lands in ``outputs/``.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

from src.charts import build_charts
from src.detect import run_isolation_forest, run_rules
from src.evaluate import (match_alerts, metrics_table, recall_by_difficulty,
                          score_isolation_forest)
from src.generate_logs import Generator
from src.report import write_reports

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "generated"
OUT = ROOT / "outputs"


def main():
    t0 = time.time()
    DATA.mkdir(parents=True, exist_ok=True)
    (OUT / "charts").mkdir(parents=True, exist_ok=True)

    print("1/5  Generating simulated logs (seed 42) …")
    data = Generator().run()
    for name in ("users", "auth", "proxy", "admin", "truth", "benign"):
        filename = {"auth": "auth_logs", "proxy": "proxy_logs",
                    "admin": "admin_audit", "truth": "ground_truth",
                    "benign": "benign_anomalies", "users": "users"}[name]
        data[name].to_csv(DATA / f"{filename}.csv", index=False)
    m = data["meta"]
    print(f"     {m['auth_events']:,} auth + {m['proxy_events']:,} proxy + "
          f"{m['admin_events']:,} admin events, {m['users']} users, {m['days']} days")
    print(f"     {m['injected_incidents']} injected incidents, "
          f"{m['benign_anomalies']} benign anomalies")

    print("2/5  Running five rule-based detectors …")
    alerts, extra = run_rules(data)
    alerts, missed = match_alerts(alerts, data["truth"], data["benign"])
    metrics = metrics_table(alerts, data["truth"])
    difficulty = recall_by_difficulty(alerts, data["truth"])
    print(metrics[["label", "injected", "alerts", "true_positives",
                   "false_positives", "false_negatives", "precision",
                   "recall", "f1"]].to_string(index=False))

    print("3/5  Ranking user-days with an Isolation Forest …")
    feats = run_isolation_forest(data)
    feats, model = score_isolation_forest(feats, data["truth"], alerts)
    print(f"     {model['flagged']} of {model['user_days']:,} user-days flagged: "
          f"precision {model['precision']}, recall {model['recall']}, "
          f"F1 {model['f1']}; it surfaced "
          f"{model['missed_incidents_with_a_flagged_day']} incidents the rules missed")

    print("4/5  Drawing charts …")
    charts, examples = build_charts(data, alerts, metrics, feats,
                                    extra["daily_proxy"], OUT / "charts")

    print("5/5  Writing triage reports and tables …")
    n_reports = write_reports(alerts, data, OUT / "incident_reports")
    metrics.to_csv(OUT / "detection_metrics.csv", index=False)
    difficulty.to_csv(OUT / "recall_by_difficulty.csv", index=False)
    alerts.to_csv(OUT / "alerts_scored.csv", index=False)
    missed.to_csv(OUT / "missed_incidents.csv", index=False)
    alerts[alerts.verdict == "false_positive"].to_csv(
        OUT / "false_positives.csv", index=False)
    feats.head(200).to_csv(OUT / "isolation_forest_top200.csv", index=False)
    data["truth"].to_csv(OUT / "ground_truth.csv", index=False)

    fp_by_cause = (alerts[alerts.verdict == "false_positive"]
                   .fp_cause.value_counts().to_dict())
    summary = {"dataset": m,
               "rules": metrics.to_dict("records"),
               "recall_by_difficulty": difficulty.to_dict("records"),
               "false_positives_by_cause": {k: int(v) for k, v in fp_by_cause.items()},
               "alerts_per_day": round(len(alerts) / m["days"], 2),
               "isolation_forest": model,
               "example_alerts": examples,
               "reports_written": n_reports,
               "charts": [c.name for c in charts],
               "runtime_seconds": round(time.time() - t0, 1)}
    (OUT / "metrics.json").write_text(json.dumps(summary, indent=2, default=str))
    (OUT / "false_positive_analysis.md").write_text(fp_analysis(alerts, missed))
    print(f"\nDone in {summary['runtime_seconds']}s — {len(charts)} charts, "
          f"{n_reports} triage reports, metrics in outputs/metrics.json")
    return summary


CAUSE_NOTES = {
    "vpn_egress": "A new VPN egress range in Singapore that nobody added to the "
                  "identity provider's allowlist. The fix isn't a looser speed "
                  "threshold; it's feeding VPN ranges into the detection as a "
                  "lookup, with an owner and an expiry date.",
    "password_reset": "Users retrying an old password on their own device before "
                      "resetting it. These carry the user's known device and home "
                      "IP, so device/IP familiarity would demote most of them "
                      "without touching the attempt threshold.",
    "emergency_grant": "Outage access granted before the paperwork. The detector "
                       "is arguably right to shout — unticketed Domain Admins "
                       "should be uncomfortable — and the real fix is retrospective "
                       "ticket linking, not suppression.",
    "app_telemetry": "A newly rolled-out collaboration app heartbeating every 15 "
                     "minutes. Prevalence solves this: a domain contacted regularly "
                     "by many hosts is software, while the same pattern on one host "
                     "is worth an analyst's morning.",
    "bulk_legit_upload": "Audit packs, campaign video, backup verification. Volume "
                         "alone can't separate a deliverable from a theft; the next "
                         "version needs destination reputation, first-seen checks "
                         "and data classification.",
    "secondary_alert_brute_force": "Not noise at all. A brute force succeeded from "
                                   "abroad overnight, so the real user's morning "
                                   "login created an impossible leg. Strict scoring "
                                   "counts it as a false positive for the travel rule "
                                   "because the incident is already counted, but "
                                   "operationally it's corroboration — correlation "
                                   "should merge it into the brute-force incident and "
                                   "raise that incident's severity.",
}


def fp_analysis(alerts, missed):
    fps = alerts[alerts.verdict == "false_positive"]
    out = ["# False positives and misses, explained", "",
           "Generated by `run_pipeline.py` from the scored alerts. Every false "
           "positive is traced to the benign anomaly (or real incident) that "
           "caused it, because 'precision 0.60' on its own tells a team nothing "
           "about what to fix first.", "",
           f"## False positives ({len(fps)})", ""]
    for cause, grp in fps.groupby("fp_cause"):
        out += [f"### {cause} — {len(grp)} alert(s)", "",
                CAUSE_NOTES.get(cause, "Ordinary behaviour crossed the threshold."), ""]
        for a in grp.itertuples():
            out.append(f"- **{a.alert_id}** ({a.type}, {a.start:%Y-%m-%d %H:%M}) "
                       f"{a.summary} — _{a.fp_explanation}_")
        out.append("")
    out += [f"## Missed incidents ({len(missed)})", "",
            "All of them are in the subtle tier, and each one is a deliberate "
            "consequence of a threshold rather than a bug. Lowering a threshold "
            "to catch one of these buys a known quantity of noise, which is the "
            "trade a detection engineer actually makes.", "",
            "| Incident | Type | User | Difficulty | What happened |",
            "|---|---|---|---|---|"]
    for t in missed.itertuples():
        out.append(f"| {t.incident_id} | {t.type} | {t.user_id} | {t.difficulty} "
                   f"| {t.description} |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    main()
