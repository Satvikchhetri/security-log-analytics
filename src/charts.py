"""Charts. Every figure is drawn from the run's own outputs, and the two
worked examples are picked programmatically from true positives so they can
never drift away from the data."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .evaluate import LABELS, TYPES

INK, MUTED, GRID = "#1a2332", "#5b6b7f", "#d9e0e8"
RED, AMBER, TEAL, NAVY, GREY = "#c0392b", "#d98e04", "#0e7c7b", "#24507a", "#8a99ad"
TYPE_COLORS = {"brute_force": RED, "impossible_travel": "#7d3c98",
               "privilege_escalation": "#b03a5b", "beaconing": AMBER,
               "data_exfiltration": NAVY}

plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white",
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
    "axes.edgecolor": GRID, "axes.labelcolor": INK, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.titlesize": 13, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "figure.dpi": 160, "savefig.bbox": "tight",
})


def _clean(ax, title, subtitle=None):
    ax.set_title(title, pad=18 if subtitle else 10)
    if subtitle:
        ax.text(0, 1.02, subtitle, transform=ax.transAxes, color=MUTED, fontsize=9)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=0.7)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def _save(fig, out, name):
    path = Path(out) / name
    fig.savefig(path)
    plt.close(fig)
    return path


def incident_timeline(data, alerts, out):
    truth = data["truth"]
    caught = set(alerts.loc[alerts.verdict == "true_positive", "matched_incident"])
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(11, 6.4), sharex=True,
                                  gridspec_kw={"height_ratios": [3, 1.4], "hspace": 0.12})
    for i, kind in enumerate(TYPES):
        t = truth[truth.type == kind]
        hit = t[t.incident_id.isin(caught)]
        miss = t[~t.incident_id.isin(caught)]
        ax.scatter(hit.start, [i] * len(hit), s=95, color=TYPE_COLORS[kind],
                   zorder=3, label="Injected and detected" if i == 0 else None)
        ax.scatter(miss.start, [i] * len(miss), s=130, facecolors="none",
                   edgecolors=RED, lw=1.8, marker="X", zorder=3,
                   label="Injected and missed" if i == 0 else None)
        fp = alerts[(alerts.type == kind) & (alerts.verdict == "false_positive")]
        ax.scatter(fp.start, [i - 0.28] * len(fp), s=55, color=GREY, marker="^",
                   zorder=3, label="False-positive alert" if i == 0 else None)
    ax.set_yticks(range(len(TYPES)), [LABELS[t] for t in TYPES])
    ax.set_ylim(-0.7, len(TYPES) - 0.3)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.22), ncol=3)
    _clean(ax, "Every injected incident, and whether the rules saw it")
    ax.grid(axis="x", color=GRID, lw=0.6)

    days = pd.date_range(data["meta"]["start"], data["meta"]["end"], freq="D")
    volume = pd.DataFrame({"date": days})
    for name in ("auth", "proxy"):
        c = data[name].timestamp.dt.normalize().value_counts()
        volume[name] = volume.date.map(c).fillna(0)
    ax2.bar(volume.date, volume.proxy / 1000, width=0.8, color=NAVY, alpha=0.85,
            label="Proxy requests")
    ax2.bar(volume.date, volume.auth / 1000, width=0.8, bottom=volume.proxy / 1000,
            color=TEAL, label="Authentication events")
    ax2.set_ylabel("Events per day\n(thousands)")
    ax2.set_ylim(0, 9.2)
    ax2.legend(frameon=False, ncol=2, loc="upper right")
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    _clean(ax2, "")
    ax2.set_title("")
    fig.text(0.01, -0.01, "Simulated logs, seed 42. Weekends are the visible dips; "
             "misses cluster nowhere in particular, which is the point — they are "
             "quiet, not unlucky.", color=MUTED, fontsize=8.5)
    return _save(fig, out, "01_incident_timeline.png")


def detection_performance(metrics, out):
    m = metrics[metrics.type != "overall"]
    overall = metrics[metrics.type == "overall"].iloc[0]
    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    x, w = np.arange(len(m)), 0.26
    for k, (col, color) in enumerate([("precision", NAVY), ("recall", TEAL), ("f1", AMBER)]):
        bars = ax.bar(x + (k - 1) * w, m[col], w, label=col.upper() if col == "f1" else col.title(),
                      color=color)
        ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=9, color=INK)
    ax.axhline(overall.f1, color=RED, ls="--", lw=1.2)
    ax.text(0.98, 0.98, f"Overall F1 {overall.f1:.2f}  "
            f"(precision {overall.precision:.2f}, recall {overall.recall:.2f})",
            color=RED, ha="right", va="top", transform=ax.transAxes, fontsize=9.5)
    ax.set_xticks(x, m.label)
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("Score")
    ax.legend(frameon=False, ncol=3, loc="upper left")
    _clean(ax, "Detection quality by incident type",
           "12 injected incidents per type. No rule was tuned against these labels.")
    return _save(fig, out, "02_detection_performance.png")


def confusion(metrics, out):
    m = metrics[metrics.type != "overall"].iloc[::-1]
    fig, ax = plt.subplots(figsize=(10.5, 4.8))
    y = np.arange(len(m))
    ax.barh(y, m.true_positives, color=TEAL, label="True positives (caught)")
    ax.barh(y, m.false_negatives, left=m.true_positives, color=RED,
            label="False negatives (missed)")
    ax.barh(y, -m.false_positives, color=GREY, label="False positives (wasted triage)")
    for i, r in enumerate(m.itertuples()):
        ax.text(r.true_positives / 2, i, int(r.true_positives), ha="center",
                va="center", color="white", fontweight="bold")
        ax.text(r.true_positives + r.false_negatives / 2, i, int(r.false_negatives),
                ha="center", va="center", color="white", fontweight="bold")
        ax.text(-r.false_positives / 2, i, int(r.false_positives), ha="center",
                va="center", color="white", fontweight="bold")
    ax.axvline(0, color=INK, lw=1)
    ax.set_yticks(y, m.label)
    ax.set_xlabel("Alerts that wasted time  ←    →  What happened to the 12 real incidents")
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.24), ncol=3)
    _clean(ax, "The two ways a detector can be wrong, side by side",
           "Impossible travel carries the most false positives — five of them are real "
           "compromises already counted under brute force.")
    ax.grid(axis="x", color=GRID, lw=0.7)
    ax.grid(axis="y", visible=False)
    return _save(fig, out, "03_confusion_by_type.png")


def beaconing_example(data, alerts, out):
    tp = alerts[(alerts.type == "beaconing") & (alerts.verdict == "true_positive")]
    proxy = data["proxy"]
    # Longest-running true positive whose user also browsed normally that
    # day, so the contrast line is real rather than borrowed from someone else.
    alert = None
    for _, cand in tp.assign(span=tp.end - tp.start).sort_values("span", ascending=False).iterrows():
        day_rows = proxy[(proxy.user_id == cand.user_id)
                         & (proxy.timestamp.dt.normalize() == cand.start.normalize())
                         & (proxy.domain != json.loads(cand.evidence)["domain"])]
        if len(day_rows) >= 10:
            alert = cand
            break
    ev = json.loads(alert.evidence)
    beacon = proxy[(proxy.user_id == alert.user_id) & (proxy.domain == ev["domain"])] \
        .sort_values("timestamp")
    gaps = beacon.timestamp.diff().dt.total_seconds().dropna() / 60
    # Same user, same day, ordinary browsing for contrast.
    day = alert.start.normalize()
    human = proxy[(proxy.user_id == alert.user_id)
                  & (proxy.timestamp.dt.normalize() == day)
                  & (proxy.domain != ev["domain"])].sort_values("timestamp")
    human_gaps = human.timestamp.diff().dt.total_seconds().dropna() / 60

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11, 4.8),
                                  gridspec_kw={"width_ratios": [1.6, 1]})
    ax.plot(range(1, len(gaps) + 1), gaps.values, color=RED, lw=1.6, marker="o",
            ms=4, label=f"{ev['domain']} (beacon)")
    ax.plot(range(1, len(human_gaps) + 1), human_gaps.values, color=GREY, lw=1.2,
            marker="o", ms=3.5, label="Same user, ordinary browsing")
    ax.axhline(ev["median_interval_minutes"], color=RED, ls=":", lw=1.2)
    ax.set_xlabel("Request number in sequence")
    ax.set_ylabel("Minutes since previous request")
    ax.legend(frameon=False, fontsize=9)
    _clean(ax, f"Beaconing looks like a metronome — {alert.alert_id}",
           f"{alert.user_id}, {day.date()}: {ev['requests']} POSTs, interval CV {ev['interval_cv']}")

    stats_note = ("Coefficient of variation\n(sd / mean of the gaps)")
    vals = [ev["interval_cv"], float(human_gaps.std() / human_gaps.mean())]
    bars = ax2.bar(["Beacon", "Browsing"], vals, color=[RED, GREY], width=0.55)
    ax2.axhline(0.20, color=NAVY, ls="--", lw=1.3)
    ax2.text(1.42, 0.22, "Alert threshold 0.20", color=NAVY, ha="right", fontsize=9)
    ax2.bar_label(bars, fmt="%.2f", padding=4, fontweight="bold")
    ax2.set_ylim(0, max(vals) * 1.25)
    ax2.set_ylabel(stats_note)
    _clean(ax2, "Why one number separates them")
    return _save(fig, out, "04_beaconing_example.png"), alert


def exfiltration_example(data, alerts, daily, out):
    tp = alerts[(alerts.type == "data_exfiltration")
                & (alerts.verdict == "true_positive")].copy()
    tp["mb"] = tp.evidence.map(lambda e: json.loads(e)["bytes_out_mb"])
    alert = tp.loc[tp.mb.idxmax()]
    ev = json.loads(alert.evidence)
    u = daily[daily.user_id == alert.user_id].sort_values("date")
    fig, ax = plt.subplots(figsize=(11, 5))
    colors = [RED if d == pd.Timestamp(ev["date"]) else NAVY for d in u.date]
    ax.bar(u.date, u.bytes_out / 1024**2, width=0.85, color=colors)
    ax.set_yscale("log")
    ax.axhline(ev["median_day_mb"], color=TEAL, ls="-", lw=1.4,
               label=f"User's median day ({ev['median_day_mb']:.2f} MB)")
    ax.axhline(50, color=AMBER, ls="--", lw=1.4, label="Absolute floor (50 MB)")
    ax.annotate(f"{ev['bytes_out_mb']:,.0f} MB to {ev['top_destination']}\n"
                f"{ev['multiple_of_median']:,.0f}x the median day, robust z {ev['robust_z']:,.0f}",
                xy=(pd.Timestamp(ev["date"]), ev["bytes_out_mb"]),
                xytext=(18, -4), textcoords="offset points", color=RED,
                fontweight="bold", fontsize=9.5,
                arrowprops={"arrowstyle": "->", "color": RED})
    ax.set_ylabel("MB uploaded per day (log scale)")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    ax.set_ylim(0.15, 9000)
    ax.legend(frameon=False, loc="upper right")
    _clean(ax, f"One user's uploads for 45 days — {alert.alert_id}",
           f"{alert.user_id}. Log scale, because on a linear axis every ordinary day "
           "would be invisible.")
    return _save(fig, out, "05_exfiltration_example.png"), alert


def anomaly_queue(feats, out):
    f = feats.head(200).reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(10.5, 5))
    ax.fill_between(range(1, 201), f.is_incident_day.cumsum(), color=TEAL, alpha=0.16)
    ax.plot(range(1, 201), f.is_incident_day.cumsum(), color=TEAL, lw=2.2,
            label="Incident user-days found")
    total = int(feats.is_incident_day.sum())
    ax.axhline(total, color=RED, ls="--", lw=1.2)
    ax.text(200, total + 1.5, f"All {total} incident user-days", color=RED, ha="right")
    for k in (25, 50, 100):
        found = int(f.head(k).is_incident_day.sum())
        ax.scatter([k], [found], color=NAVY, zorder=4, s=55)
        ax.annotate(f"Top {k}: {found} real\n({found/k:.0%} precision)", (k, found),
                    xytext=(8, -28), textcoords="offset points", fontsize=9, color=NAVY)
    ax.set_xlabel("User-days an analyst reviews, in anomaly-score order")
    ax.set_ylabel("Cumulative incident user-days")
    ax.legend(frameon=False, loc="lower right")
    _clean(ax, "What the Isolation Forest queue is worth",
           f"{len(feats):,} user-days ranked without labels. The curve bends early, "
           "which is what makes a morning queue workable.")
    return _save(fig, out, "06_isolation_forest_queue.png")


def alert_volume(alerts, data, out):
    days = pd.date_range(data["meta"]["start"], data["meta"]["end"], freq="D")
    a = alerts.copy()
    a["date"] = a.start.dt.normalize()
    table = (a.pivot_table(index="date", columns="type", values="alert_id",
                           aggfunc="count").reindex(days).fillna(0))
    fig, ax = plt.subplots(figsize=(11, 4.6))
    bottom = np.zeros(len(days))
    for kind in TYPES:
        if kind not in table:
            continue
        ax.bar(days, table[kind], width=0.85, bottom=bottom,
               color=TYPE_COLORS[kind], label=LABELS[kind])
        bottom += table[kind].values
    ax.set_ylabel("Alerts per day")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    ax.legend(frameon=False, ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.18),
              fontsize=9)
    mean = len(alerts) / len(days)
    _clean(ax, f"Alert volume: {len(alerts)} alerts in {len(days)} days "
               f"({mean:.1f} a day for 300 users)",
           "The number that decides whether a detection set survives contact with a real team.")
    return _save(fig, out, "07_alert_volume.png")


def build_charts(data, alerts, metrics, feats, daily, out):
    Path(out).mkdir(parents=True, exist_ok=True)
    paths = [incident_timeline(data, alerts, out),
             detection_performance(metrics, out),
             confusion(metrics, out)]
    p, beacon_alert = beaconing_example(data, alerts, out)
    paths.append(p)
    p, exfil_alert = exfiltration_example(data, alerts, daily, out)
    paths.append(p)
    paths.append(anomaly_queue(feats, out))
    paths.append(alert_volume(alerts, data, out))
    return paths, {"beacon_alert": beacon_alert.alert_id,
                   "exfil_alert": exfil_alert.alert_id}
