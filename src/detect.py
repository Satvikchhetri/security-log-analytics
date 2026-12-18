"""Detection logic: five explainable rules plus one unsupervised model.

The thresholds below are the kind a SOC would start from -- account-lockout
neighbourhoods for brute force, commercial-flight speed for travel, change-
ticket discipline for privilege grants -- and they were fixed *before*
scoring, not tuned against the ground truth. That matters: tuning on the
test set is how portfolio projects end up claiming 100%, and it is also how
real detections fail in production. Where a rule misses a subtle case, the
evaluation keeps the miss and the README explains it.

Every detector returns alerts in one shared schema so scoring, charting and
triage reporting never need to know which rule fired.
"""

from __future__ import annotations

import json
import math
from datetime import timedelta

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

from .generate_logs import SENSITIVE_GROUPS

# --------------------------------------------------------------------------
# Thresholds, in one place so a reviewer can argue with them.
# --------------------------------------------------------------------------
THRESHOLDS = {
    # >=10 failures from one IP in 10 min catches noisy guessing; the wider
    # >=25 in 6h window exists because slow attacks deliberately stay under
    # lockout-style short windows.
    "brute_force_short": (10, 10),        # (failures, minutes)
    "brute_force_long": (25, 360),
    # 800 km/h is above a commercial flight's door-to-door average; the
    # 400 km floor stops geolocation jitter between nearby cities alerting.
    "travel_speed_kmh": 800,
    "travel_min_distance_km": 400,
    # Beaconing: enough repeats to judge regularity, inter-arrival
    # coefficient of variation under 0.20 (human browsing sits far above).
    "beacon_min_requests": 16,
    "beacon_max_cv": 0.20,
    "beacon_interval_seconds": (60, 3600),
    # Exfiltration needs both size and surprise: 50 MB in a day AND at least
    # 8x the user's own median day, so heavy legitimate users aren't punished
    # for their baseline and quiet users aren't flagged for 2 MB.
    "exfil_min_bytes": 50 * 1024 * 1024,
    "exfil_median_multiple": 8,
    "exfil_robust_z": 6,
}

_alert_n = 0


def _alert(kind, user, start, end, severity, summary, evidence):
    global _alert_n
    _alert_n += 1
    return {"alert_id": f"AL-{_alert_n:03d}", "type": kind, "user_id": user,
            "start": pd.Timestamp(start), "end": pd.Timestamp(end),
            "severity": severity, "summary": summary,
            "evidence": json.dumps(evidence, default=str)}


def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


# --------------------------------------------------------------------------
# 1. Brute force -- sliding windows per (user, source IP)
# --------------------------------------------------------------------------
def detect_brute_force(auth):
    alerts = []
    failures = auth[auth.outcome == "failure"].sort_values("timestamp")
    for (user, ip), grp in failures.groupby(["user_id", "source_ip"]):
        times = grp.timestamp.values
        hits = []   # (start_idx, end_idx, rule)
        for count, minutes in (THRESHOLDS["brute_force_short"],
                               THRESHOLDS["brute_force_long"]):
            window = np.timedelta64(minutes, "m")
            j = 0
            for i in range(len(times)):
                while times[i] - times[j] > window:
                    j += 1
                if i - j + 1 >= count:
                    hits.append((j, i, f">={count} failures in {minutes} min"))
        if not hits:
            continue
        # Merge overlapping windows into one incident per burst, otherwise a
        # 100-attempt attack becomes 90 alerts and precision means nothing.
        hits.sort()
        merged = []
        for s, e, rule in hits:
            if merged and times[s] - times[merged[-1][1]] <= np.timedelta64(2, "h"):
                merged[-1] = (merged[-1][0], max(merged[-1][1], e),
                              merged[-1][2] | {rule})
            else:
                merged.append((s, e, {rule}))
        for s, e, rules in merged:
            burst = grp.iloc[s:e + 1]
            start, end = burst.timestamp.iloc[0], burst.timestamp.iloc[-1]
            # Did anything succeed from that IP shortly afterwards?
            after = auth[(auth.user_id == user) & (auth.source_ip == ip)
                         & (auth.outcome == "success")
                         & (auth.timestamp >= start)
                         & (auth.timestamp <= end + timedelta(hours=2))]
            severity = "critical" if len(after) else ("high" if len(burst) >= 40 else "medium")
            alerts.append(_alert(
                "brute_force", user, start, end, severity,
                f"{len(burst)} failed logins for {user} from {ip} "
                f"({burst.city.iloc[0]})"
                + (" followed by a success from the same IP" if len(after) else ""),
                {"source_ip": ip, "city": burst.city.iloc[0],
                 "failed_attempts": int(len(burst)),
                 "window_minutes": round((end - start).total_seconds() / 60, 1),
                 "rules_fired": sorted(rules),
                 "success_from_same_ip": bool(len(after)),
                 "devices": sorted(burst.device_id.unique())}))
    return alerts


# --------------------------------------------------------------------------
# 2. Impossible travel -- implied speed between consecutive successes
# --------------------------------------------------------------------------
def detect_impossible_travel(auth):
    alerts = []
    ok = auth[auth.outcome == "success"].sort_values(["user_id", "timestamp"])
    for user, grp in ok.groupby("user_id"):
        grp = grp.reset_index(drop=True)
        flagged = []
        for i in range(1, len(grp)):
            a, b = grp.iloc[i - 1], grp.iloc[i]
            if a.city == b.city:
                continue
            dist = haversine_km(a.latitude, a.longitude, b.latitude, b.longitude)
            hours = (b.timestamp - a.timestamp).total_seconds() / 3600
            if hours <= 0:
                continue
            speed = dist / hours
            if (dist >= THRESHOLDS["travel_min_distance_km"]
                    and speed >= THRESHOLDS["travel_speed_kmh"]):
                flagged.append((a, b, dist, speed))
        # One foreign login creates two impossible legs (out and back).
        # Collapse legs within 12h into a single incident.
        groups = []
        for item in flagged:
            if groups and item[0].timestamp - groups[-1][-1][1].timestamp <= timedelta(hours=12):
                groups[-1].append(item)
            else:
                groups.append([item])
        for g in groups:
            a, b, dist, speed = max(g, key=lambda x: x[3])
            alerts.append(_alert(
                "impossible_travel", user, g[0][0].timestamp, g[-1][1].timestamp,
                "high" if not b.mfa_used else "medium",
                f"{user} logged in from {a.city} and {b.city} "
                f"({dist:,.0f} km apart) implying {speed:,.0f} km/h",
                {"from_city": a.city, "to_city": b.city,
                 "distance_km": round(dist), "implied_speed_kmh": round(speed),
                 "gap_minutes": round((b.timestamp - a.timestamp).total_seconds() / 60),
                 "from_ip": a.source_ip, "to_ip": b.source_ip,
                 "mfa_on_second_login": bool(b.mfa_used),
                 "device_on_second_login": b.device_id,
                 "impossible_legs": len(g)}))
    return alerts


# --------------------------------------------------------------------------
# 3. Privilege escalation -- sensitive group + a broken control
# --------------------------------------------------------------------------
def detect_privilege_escalation(admin, users):
    alerts = []
    admin_ids = set(users[users.is_it_admin].user_id)
    sensitive = admin[admin.group_name.isin(SENSITIVE_GROUPS)]
    for _, r in sensitive.iterrows():
        reasons = []
        if not str(r.ticket_id).strip():
            reasons.append("no change ticket")
        if r.actor_id not in admin_ids:
            reasons.append(f"actor {r.actor_id} is not an IT admin")
        if r.actor_id == r.target_user:
            reasons.append("self-grant")
        if r.timestamp.hour < 7 or r.timestamp.hour >= 21:
            reasons.append(f"off hours ({r.timestamp:%H:%M})")
        if not reasons:
            continue   # ticketed, IT actor, business hours: looks like work
        alerts.append(_alert(
            "privilege_escalation", r.target_user, r.timestamp,
            r.timestamp + timedelta(minutes=5),
            "critical" if len(reasons) >= 2 else "high",
            f"{r.actor_id} added {r.target_user} to {r.group_name}: "
            + ", ".join(reasons),
            {"actor": r.actor_id, "group": r.group_name,
             "ticket_id": r.ticket_id or None, "reasons": reasons,
             "actor_department": r.actor_department}))
    return alerts


# --------------------------------------------------------------------------
# 4. Beaconing -- regularity of inter-arrival times per user/domain/day
# --------------------------------------------------------------------------
def beacon_stats(proxy):
    """Inter-arrival statistics for every user/domain/day with repeats."""
    rows = []
    proxy = proxy.copy()
    proxy["date"] = proxy.timestamp.dt.date
    for (user, domain, date), grp in proxy.groupby(["user_id", "domain", "date"]):
        if len(grp) < 6:
            continue
        times = grp.timestamp.sort_values()
        gaps = times.diff().dt.total_seconds().dropna().values
        gaps = gaps[gaps > 0]
        if len(gaps) < 5:
            continue
        rows.append({
            "user_id": user, "domain": domain, "date": date,
            "requests": len(grp), "category": grp.category.iloc[0],
            "median_gap_s": float(np.median(gaps)),
            "gap_cv": float(np.std(gaps) / np.mean(gaps)) if np.mean(gaps) else np.nan,
            "bytes_out_mean": float(grp.bytes_out.mean()),
            "start": times.iloc[0], "end": times.iloc[-1]})
    return pd.DataFrame(rows)


def detect_beaconing(proxy):
    stats = beacon_stats(proxy)
    lo, hi = THRESHOLDS["beacon_interval_seconds"]
    hits = stats[(stats.requests >= THRESHOLDS["beacon_min_requests"])
                 & (stats.gap_cv <= THRESHOLDS["beacon_max_cv"])
                 & (stats.median_gap_s.between(lo, hi))]
    alerts = []
    for _, r in hits.iterrows():
        alerts.append(_alert(
            "beaconing", r.user_id, r.start, r.end,
            "high" if r.category == "uncategorized" else "medium",
            f"{r.user_id} contacted {r.domain} {int(r.requests)} times every "
            f"~{r.median_gap_s/60:.0f} min (interval CV {r.gap_cv:.2f})",
            {"domain": r.domain, "category": r.category,
             "requests": int(r.requests),
             "median_interval_minutes": round(r.median_gap_s / 60, 1),
             "interval_cv": round(float(r.gap_cv), 3),
             "mean_bytes_out": round(float(r.bytes_out_mean))}))
    return alerts, stats


# --------------------------------------------------------------------------
# 5. Data exfiltration -- robust per-user baseline on daily bytes out
# --------------------------------------------------------------------------
def daily_proxy(proxy):
    p = proxy.copy()
    p["date"] = p.timestamp.dt.normalize()
    return (p.groupby(["user_id", "date"])
              .agg(requests=("domain", "size"), bytes_out=("bytes_out", "sum"),
                   bytes_in=("bytes_in", "sum"), domains=("domain", "nunique"))
              .reset_index())


def detect_exfiltration(proxy):
    daily = daily_proxy(proxy)
    # Median + MAD rather than mean + sd: the exfiltration day itself would
    # inflate a mean/sd baseline and partly hide in it.
    base = daily.groupby("user_id").bytes_out.agg(["median", "count"]).reset_index()
    mad = (daily.merge(base[["user_id", "median"]], on="user_id")
                .assign(dev=lambda d: (d.bytes_out - d["median"]).abs())
                .groupby("user_id").dev.median().rename("mad").reset_index())
    daily = daily.merge(base, on="user_id").merge(mad, on="user_id")
    daily["robust_z"] = 0.6745 * (daily.bytes_out - daily["median"]) / daily.mad.replace(0, np.nan)
    daily["multiple"] = daily.bytes_out / daily["median"]
    hits = daily[(daily.bytes_out >= THRESHOLDS["exfil_min_bytes"])
                 & (daily.multiple >= THRESHOLDS["exfil_median_multiple"])
                 & (daily.robust_z >= THRESHOLDS["exfil_robust_z"])]
    alerts = []
    for _, r in hits.iterrows():
        day_rows = proxy[(proxy.user_id == r.user_id)
                         & (proxy.timestamp.dt.normalize() == r.date)]
        top = (day_rows.groupby(["domain", "category"]).bytes_out.sum()
                       .sort_values(ascending=False))
        alerts.append(_alert(
            "data_exfiltration", r.user_id, day_rows.timestamp.min(),
            day_rows.timestamp.max(),
            "critical" if r.bytes_out > 500 * 1024 * 1024 else "high",
            f"{r.user_id} uploaded {r.bytes_out/1024**2:,.0f} MB on "
            f"{r.date.date()}, {r.multiple:,.0f}x their median day, "
            f"mostly to {top.index[0][0]}",
            {"date": str(r.date.date()), "bytes_out_mb": round(r.bytes_out / 1024**2, 1),
             "median_day_mb": round(r["median"] / 1024**2, 3),
             "multiple_of_median": round(float(r.multiple), 1),
             "robust_z": round(float(r.robust_z), 1),
             "top_destination": top.index[0][0], "top_category": top.index[0][1],
             "top_destination_mb": round(float(top.iloc[0]) / 1024**2, 1),
             "requests_that_day": int(r.requests)}))
    return alerts, daily


def run_rules(data):
    global _alert_n
    _alert_n = 0
    beacon_alerts, beacon = detect_beaconing(data["proxy"])
    exfil_alerts, daily = detect_exfiltration(data["proxy"])
    alerts = (detect_brute_force(data["auth"])
              + detect_impossible_travel(data["auth"])
              + detect_privilege_escalation(data["admin"], data["users"])
              + beacon_alerts + exfil_alerts)
    df = pd.DataFrame(alerts).sort_values("start").reset_index(drop=True)
    df["alert_id"] = [f"AL-{i+1:03d}" for i in range(len(df))]
    return df, {"beacon_stats": beacon, "daily_proxy": daily}


# --------------------------------------------------------------------------
# Unsupervised layer: Isolation Forest over user-days
# --------------------------------------------------------------------------
FEATURES = ["failed_logins", "successful_logins", "distinct_cities",
            "off_hours_logins", "no_mfa_logins", "unknown_device_logins",
            "proxy_requests", "distinct_domains", "log_bytes_out",
            "log_bytes_in", "max_requests_one_domain", "uncategorized_requests",
            "file_sharing_requests", "privilege_grants_received",
            "sensitive_grants_received"]


def user_day_features(data):
    auth, proxy, admin = data["auth"].copy(), data["proxy"].copy(), data["admin"].copy()
    for df in (auth, proxy, admin):
        df["date"] = df.timestamp.dt.normalize()
    a = auth.groupby(["user_id", "date"]).apply(
        lambda g: pd.Series({
            "failed_logins": (g.outcome == "failure").sum(),
            "successful_logins": (g.outcome == "success").sum(),
            "distinct_cities": g.city.nunique(),
            "off_hours_logins": ((g.timestamp.dt.hour < 7) | (g.timestamp.dt.hour >= 21)).sum(),
            "no_mfa_logins": ((g.outcome == "success") & (~g.mfa_used)).sum(),
            "unknown_device_logins": (g.device_id == "unknown").sum()}),
        include_groups=False).reset_index()
    p = proxy.groupby(["user_id", "date"]).apply(
        lambda g: pd.Series({
            "proxy_requests": len(g), "distinct_domains": g.domain.nunique(),
            "log_bytes_out": np.log1p(g.bytes_out.sum()),
            "log_bytes_in": np.log1p(g.bytes_in.sum()),
            "max_requests_one_domain": g.domain.value_counts().max(),
            "uncategorized_requests": (g.category == "uncategorized").sum(),
            "file_sharing_requests": (g.category == "file_sharing").sum()}),
        include_groups=False).reset_index()
    d = admin.groupby(["target_user", "date"]).apply(
        lambda g: pd.Series({
            "privilege_grants_received": len(g),
            "sensitive_grants_received": g.group_name.isin(SENSITIVE_GROUPS).sum()}),
        include_groups=False).reset_index().rename(columns={"target_user": "user_id"})
    feats = a.merge(p, on=["user_id", "date"], how="outer") \
             .merge(d, on=["user_id", "date"], how="left")
    return feats.fillna(0).sort_values(["date", "user_id"]).reset_index(drop=True)


def run_isolation_forest(data, contamination=0.008):
    """Rank user-days by weirdness, without ever seeing a label.

    ``contamination`` is a triage-budget decision, not an accuracy knob:
    0.8% of user-days is roughly the queue one analyst could actually work
    through each morning, and the evaluation reports what that queue contains.
    """
    feats = user_day_features(data)
    X = StandardScaler().fit_transform(feats[FEATURES].astype(float))
    model = IsolationForest(n_estimators=300, contamination=contamination,
                            random_state=42, n_jobs=-1)
    feats["anomaly_score"] = -model.fit(X).score_samples(X)   # higher = weirder
    feats["flagged"] = model.predict(X) == -1
    return feats.sort_values("anomaly_score", ascending=False).reset_index(drop=True)
