"""Scoring alerts against the injected ground truth.

Matching is one-to-one and deliberately strict: an alert only counts as a
true positive when the type and user agree *and* the time windows overlap.
One alert cannot claim two incidents, and two alerts cannot both claim the
same incident -- the duplicate stays a false positive, which is exactly how
an analyst experiences duplicate alerting.

The Isolation Forest is scored separately at user-day level. Folding it into
the rule numbers would double-count incidents that both layers found and
hide the real question, which is what the model adds on top of the rules.
"""

from __future__ import annotations

from datetime import timedelta

import pandas as pd

TYPES = ["brute_force", "impossible_travel", "privilege_escalation",
         "beaconing", "data_exfiltration"]
LABELS = {"brute_force": "Brute force", "impossible_travel": "Impossible travel",
          "privilege_escalation": "Privilege escalation", "beaconing": "Beaconing",
          "data_exfiltration": "Data exfiltration"}


def _overlaps(a_start, a_end, b_start, b_end, slack=timedelta(hours=6)):
    return a_start - slack <= b_end and b_start - slack <= a_end


def match_alerts(alerts, truth, benign):
    alerts = alerts.copy()
    alerts["matched_incident"] = ""
    alerts["verdict"] = "false_positive"
    claimed = set()
    # Loudest first, so a weak duplicate never steals an incident from the
    # alert that actually describes it.
    order = alerts.sort_values("start").index
    for idx in order:
        a = alerts.loc[idx]
        candidates = truth[(truth.type == a.type) & (truth.user_id == a.user_id)
                           & (~truth.incident_id.isin(claimed))]
        for _, t in candidates.iterrows():
            if _overlaps(a.start, a.end, t.start, t.end):
                alerts.loc[idx, "matched_incident"] = t.incident_id
                alerts.loc[idx, "verdict"] = "true_positive"
                claimed.add(t.incident_id)
                break

    # Explain every false positive we can: which benign anomaly caused it?
    alerts["fp_cause"] = ""
    alerts["fp_explanation"] = ""
    for idx, a in alerts[alerts.verdict == "false_positive"].iterrows():
        cands = benign[(benign.detector_type == a.type)
                       & (benign.user_id == a.user_id)]
        for _, b in cands.iterrows():
            if _overlaps(a.start, a.end, b.start, b.end, slack=timedelta(hours=12)):
                alerts.loc[idx, "fp_cause"] = b.kind
                alerts.loc[idx, "fp_explanation"] = b.description
                break
        if not alerts.loc[idx, "fp_cause"]:
            # A successful brute force also creates an impossible-travel leg
            # when the real user logs in that morning. Strictly it is a false
            # positive for *this* detector -- it didn't find a new incident --
            # but operationally it points at a real compromise, and the
            # analysis should say so rather than calling it noise.
            other = truth[(truth.user_id == a.user_id) & (truth.type != a.type)]
            for _, t in other.iterrows():
                if _overlaps(a.start, a.end, t.start, t.end,
                             slack=timedelta(hours=24)):
                    alerts.loc[idx, "fp_cause"] = f"secondary_alert_{t.type}"
                    alerts.loc[idx, "fp_explanation"] = (
                        f"Real malicious activity, already counted under "
                        f"{t.incident_id} ({t.type}): {t.description}. "
                        "Correlation should merge it into that incident.")
                    break
        if not alerts.loc[idx, "fp_cause"]:
            alerts.loc[idx, "fp_cause"] = "baseline_noise"
            alerts.loc[idx, "fp_explanation"] = ("No injected anomaly behind it; "
                                                 "ordinary behaviour crossed the threshold")
    missed = truth[~truth.incident_id.isin(claimed)].copy()
    return alerts, missed


def _prf(tp, fp, fn):
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return precision, recall, f1


def metrics_table(alerts, truth):
    rows = []
    for kind in TYPES:
        a = alerts[alerts.type == kind]
        tp = int((a.verdict == "true_positive").sum())
        fp = int((a.verdict == "false_positive").sum())
        fn = int((truth.type == kind).sum()) - tp
        p, r, f1 = _prf(tp, fp, fn)
        rows.append({"type": kind, "label": LABELS[kind],
                     "injected": int((truth.type == kind).sum()),
                     "alerts": int(len(a)), "true_positives": tp,
                     "false_positives": fp, "false_negatives": fn,
                     "precision": round(p, 3), "recall": round(r, 3),
                     "f1": round(f1, 3)})
    tp = sum(r["true_positives"] for r in rows)
    fp = sum(r["false_positives"] for r in rows)
    fn = sum(r["false_negatives"] for r in rows)
    p, r, f1 = _prf(tp, fp, fn)
    rows.append({"type": "overall", "label": "Overall (all rules)",
                 "injected": int(len(truth)), "alerts": int(len(alerts)),
                 "true_positives": tp, "false_positives": fp,
                 "false_negatives": fn, "precision": round(p, 3),
                 "recall": round(r, 3), "f1": round(f1, 3)})
    return pd.DataFrame(rows)


def recall_by_difficulty(alerts, truth):
    caught = set(alerts.loc[alerts.verdict == "true_positive", "matched_incident"])
    t = truth.copy()
    t["caught"] = t.incident_id.isin(caught)
    out = (t.groupby("difficulty")
             .agg(injected=("incident_id", "size"), caught=("caught", "sum"))
             .reindex(["loud", "medium", "subtle"]).dropna(how="all"))
    out["recall"] = (out.caught / out.injected).round(3)
    return out.reset_index()


def score_isolation_forest(feats, truth, rule_alerts):
    """User-day labels derived from truth, used only after the model ran."""
    labelled = {}
    for _, t in truth.iterrows():
        for day in pd.date_range(t.start.normalize(), t.end.normalize(), freq="D"):
            labelled.setdefault((t.user_id, day), set()).add(t.type)
    f = feats.copy()
    f["incident_types"] = [", ".join(sorted(labelled.get((r.user_id, r.date), [])))
                           for r in f.itertuples()]
    f["is_incident_day"] = f.incident_types != ""
    flagged = f[f.flagged]
    tp = int(flagged.is_incident_day.sum())
    fp = int(len(flagged) - tp)
    fn = int(f.is_incident_day.sum() - tp)
    p, r, f1 = _prf(tp, fp, fn)

    # The useful question: does the model surface incident days the rules missed?
    rule_days = set()
    for _, a in rule_alerts[rule_alerts.verdict == "true_positive"].iterrows():
        for day in pd.date_range(a.start.normalize(), a.end.normalize(), freq="D"):
            rule_days.add((a.user_id, day))
    extra = flagged[flagged.is_incident_day
                    & ~flagged.apply(lambda x: (x.user_id, x.date) in rule_days, axis=1)]
    # Recall inside a fixed morning queue, the number a SOC lead asks about.
    queues = {}
    for n in (25, 50, 100, 200):
        top = f.head(n)
        queues[n] = {"incident_days": int(top.is_incident_day.sum()),
                     "precision_at_k": round(float(top.is_incident_day.mean()), 3)}
    summary = {
        "user_days": int(len(f)),
        "incident_user_days": int(f.is_incident_day.sum()),
        "flagged": int(len(flagged)), "true_positives": tp,
        "false_positives": fp, "false_negatives": fn,
        "precision": round(p, 3), "recall": round(r, 3), "f1": round(f1, 3),
        "incident_days_rules_missed_but_model_flagged": int(len(extra)),
        "missed_incidents_with_a_flagged_day": int(len({
            t.incident_id for _, t in truth.iterrows()
            if t.incident_id not in set(rule_alerts.loc[
                rule_alerts.verdict == "true_positive", "matched_incident"])
            and any((t.user_id == e.user_id)
                    and t.start.normalize() <= e.date <= t.end.normalize()
                    for e in extra.itertuples())})),
        "queue": queues,
        "caught_by_type": (flagged[flagged.is_incident_day].incident_types
                           .str.split(", ").explode().value_counts().to_dict()),
    }
    return f, summary
