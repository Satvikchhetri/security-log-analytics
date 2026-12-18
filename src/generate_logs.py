"""Seeded simulation of multi-source security logs with known ground truth.

Why simulate? Real SOC logs are confidential and, just as importantly, they
almost never come with complete labels -- you cannot score precision/recall
if nobody knows which incidents were missed. A seeded simulation fixes both
problems: nothing here belongs to any employer, and every injected incident
is recorded in ``ground_truth.csv`` so the detectors can be graded honestly.

Three log sources are produced for 300 users over 45 days:

* ``auth_logs``    -- identity-provider logins (success/failure, city, IP, MFA)
* ``proxy_logs``   -- web proxy requests (domain, category, bytes in/out)
* ``admin_audit``  -- directory changes (group grants, actor, change ticket)

On top of ordinary behaviour the generator injects five incident types at
three difficulty levels, plus *benign anomalies* that look suspicious on
purpose (new VPN egress, password-reset mornings, bulk client uploads,
regular app telemetry, emergency access grants, legitimate travel). The
benign anomalies are what keep the scores honest: a detector that flags
everything unusual will catch the attacks and drown the analyst.

Malicious domains use the reserved ``.example`` suffix so the dataset never
implicates a real domain. IP addresses are from documentation/private-style
ranges assembled per city; they identify nobody.
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta

import numpy as np
import pandas as pd

SEED = 42
START = datetime(2026, 3, 2)          # a Monday
N_DAYS = 45                            # 2026-03-02 .. 2026-04-15 inclusive
N_USERS = 300

# city -> (latitude, longitude, IP prefix used for that egress location)
CITIES = {
    "Delhi": (28.61, 77.21, "103.21.58"),
    "Mumbai": (19.08, 72.88, "103.27.9"),
    "Bengaluru": (12.97, 77.59, "103.36.84"),
    "Hyderabad": (17.39, 78.49, "103.41.17"),
    "Pune": (18.52, 73.86, "103.48.22"),
    "Chennai": (13.08, 80.27, "103.52.31"),
    "Kolkata": (22.57, 88.36, "103.59.44"),
    "Ahmedabad": (23.03, 72.59, "103.63.8"),
    "Jaipur": (26.91, 75.79, "103.68.91"),
    "Kochi": (9.93, 76.27, "103.72.56"),
    "Singapore": (1.35, 103.82, "128.106.44"),
    "Dubai": (25.20, 55.27, "185.60.21"),
    "Frankfurt": (50.11, 8.68, "185.220.101"),
    "Amsterdam": (52.37, 4.90, "185.244.72"),
    "London": (51.51, -0.13, "185.86.151"),
    "Kathmandu": (27.71, 85.32, "103.80.33"),
}
HOME_CITIES = ["Delhi", "Mumbai", "Bengaluru", "Hyderabad", "Pune",
               "Chennai", "Kolkata", "Ahmedabad", "Jaipur", "Kochi"]
HOME_WEIGHTS = np.array([.20, .16, .17, .11, .09, .08, .06, .05, .04, .04])
ATTACKER_CITIES = ["Frankfurt", "Amsterdam", "London", "Dubai", "Singapore"]

DEPARTMENTS = ["Engineering", "Sales", "Finance", "HR", "Marketing",
               "Operations", "IT", "Support"]
DEPT_WEIGHTS = np.array([.24, .14, .10, .06, .08, .13, .07, .18])

# domain -> (category, relative popularity). Ordinary SaaS / web traffic.
LEGIT_DOMAINS = {
    "outlook.office365.com": ("email", 10), "teams.microsoft.com": ("collaboration", 9),
    "sharepoint.com": ("file_storage", 7), "github.com": ("development", 6),
    "gitlab.com": ("development", 2), "stackoverflow.com": ("development", 4),
    "salesforce.com": ("crm", 4), "hubspot.com": ("crm", 2),
    "zoom.us": ("collaboration", 4), "slack.com": ("collaboration", 5),
    "google.com": ("search", 9), "youtube.com": ("streaming", 3),
    "linkedin.com": ("social", 3), "wikipedia.org": ("reference", 2),
    "jira.atlassian.net": ("project", 5), "confluence.atlassian.net": ("project", 3),
    "servicenow.com": ("it_service", 3), "workday.com": ("hr", 2),
    "sap.com": ("erp", 2), "tallysolutions.com": ("finance", 1),
    "figma.com": ("design", 2), "canva.com": ("design", 2),
    "aws.amazon.com": ("cloud", 3), "portal.azure.com": ("cloud", 3),
    "windowsupdate.com": ("software_update", 3), "news.example-press.in": ("news", 3),
    "irctc.co.in": ("travel", 1), "makemytrip.com": ("travel", 1),
}
SENSITIVE_GROUPS = ["Domain Admins", "Enterprise Admins", "Server Operators",
                    "Backup Operators", "Cloud Global Admins"]
ORDINARY_GROUPS = ["VPN Users", "Finance Shared Drive", "Engineering Repo Read",
                   "HR Portal Viewers", "Sales CRM Users", "Print Operators",
                   "Marketing Assets", "Support Ticket Agents"]


def _ip(rng, city, fixed_octet=None):
    octet = fixed_octet if fixed_octet is not None else int(rng.integers(10, 250))
    return f"{CITIES[city][2]}.{octet}"


def build_users(rng):
    users = []
    for i in range(1, N_USERS + 1):
        dept = rng.choice(DEPARTMENTS, p=DEPT_WEIGHTS)
        users.append({
            "user_id": f"user_{i:03d}",
            "department": dept,
            "home_city": rng.choice(HOME_CITIES, p=HOME_WEIGHTS),
            "is_it_admin": bool(dept == "IT" and rng.random() < 0.55),
            "work_start_hour": float(np.clip(rng.normal(9.6, 0.7), 7.5, 11.5)),
            "host_octet": int(rng.integers(10, 250)),
            "device_id": f"LT-{i:04d}",
        })
    df = pd.DataFrame(users)
    # Guarantee a workable IT-admin bench for the audit-log baseline.
    if df.is_it_admin.sum() < 10:
        it_idx = df.index[df.department == "IT"][:12]
        df.loc[it_idx, "is_it_admin"] = True
    return df


class Generator:
    def __init__(self, seed=SEED):
        self.rng = np.random.default_rng(seed)
        self.users = build_users(self.rng)
        self.by_id = self.users.set_index("user_id").to_dict("index")
        self.auth, self.proxy, self.admin = [], [], []
        self.truth, self.benign = [], []
        self._incident_n = 0
        self._benign_n = 0
        domains = list(LEGIT_DOMAINS)
        weights = np.array([LEGIT_DOMAINS[d][1] for d in domains], dtype=float)
        self.domains, self.domain_p = domains, weights / weights.sum()

    # -- row helpers -------------------------------------------------------
    def add_auth(self, ts, user, outcome, city, ip=None, mfa=True,
                 device=None, reason=""):
        u = self.by_id[user]
        self.auth.append({
            "timestamp": ts, "user_id": user, "department": u["department"],
            "event": "login_success" if outcome == "success" else "login_failure",
            "outcome": outcome, "city": city,
            "latitude": CITIES[city][0], "longitude": CITIES[city][1],
            "source_ip": ip or _ip(self.rng, city, u["host_octet"]),
            "mfa_used": bool(mfa and outcome == "success"),
            "device_id": device or u["device_id"],
            "failure_reason": reason if outcome == "failure" else "",
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        })

    def add_proxy(self, ts, user, domain, category, bytes_in, bytes_out,
                  method="GET", status=200):
        u = self.by_id[user]
        self.proxy.append({
            "timestamp": ts, "user_id": user, "department": u["department"],
            "source_ip": f"10.24.{u['host_octet'] % 40}.{u['host_octet']}",
            "domain": domain, "category": category, "method": method,
            "status_code": int(status), "bytes_in": int(bytes_in),
            "bytes_out": int(bytes_out),
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        })

    def add_admin(self, ts, actor, target, group, ticket, action="group_add"):
        self.admin.append({
            "timestamp": ts, "actor_id": actor, "target_user": target,
            "action": action, "group_name": group,
            "ticket_id": ticket or "",
            "actor_department": self.by_id[actor]["department"] if actor in self.by_id else "Service",
            "source_ip": "10.24.1.15",
        })

    def record_truth(self, kind, user, start, end, difficulty, description):
        self._incident_n += 1
        self.truth.append({
            "incident_id": f"GT-{self._incident_n:03d}", "type": kind,
            "user_id": user, "start": start, "end": end,
            "difficulty": difficulty, "description": description})

    def record_benign(self, kind, detector_type, user, start, end, description):
        self._benign_n += 1
        self.benign.append({
            "benign_id": f"BN-{self._benign_n:03d}", "kind": kind,
            "detector_type": detector_type, "user_id": user,
            "start": start, "end": end, "description": description})

    def pick_users(self, n, exclude_admins=False):
        pool = self.users[~self.users.is_it_admin] if exclude_admins else self.users
        return list(self.rng.choice(pool.user_id.values, size=n, replace=False))

    def random_weekday(self, lo=3, hi=N_DAYS - 3):
        while True:
            day = START + timedelta(days=int(self.rng.integers(lo, hi)))
            if day.weekday() < 5:
                return day

    # -- ordinary behaviour ------------------------------------------------
    def baseline(self):
        rng = self.rng
        trips = self._plan_travel()
        for _, u in self.users.iterrows():
            for d in range(N_DAYS):
                day = START + timedelta(days=d)
                city = trips.get((u.user_id, d), u.home_city)
                active_p = 0.93 if day.weekday() < 5 else 0.12
                if (u.user_id, d) in trips:
                    active_p = 0.97
                if rng.random() > active_p:
                    continue
                self._baseline_day(u, day, city)
        self._baseline_admin()

    def _plan_travel(self):
        """Legitimate trips: the user is simply elsewhere for 2-4 days.

        Travel happens overnight, so implied speed between the last home
        login and the first login away stays well under any sane threshold.
        A correct impossible-travel rule should *not* flag these.
        """
        trips = {}
        for user in self.pick_users(18):
            home = self.by_id[user]["home_city"]
            dest = self.rng.choice([c for c in HOME_CITIES if c != home])
            start = int(self.rng.integers(5, N_DAYS - 8))
            length = int(self.rng.integers(2, 5))
            for d in range(start, start + length):
                trips[(user, d)] = dest
            self.record_benign(
                "legitimate_travel", "impossible_travel", user,
                START + timedelta(days=start),
                START + timedelta(days=start + length),
                f"Approved business trip {home} -> {dest} ({length} days, overnight travel)")
        return trips

    def _baseline_day(self, u, day, city):
        rng = self.rng
        start_h = u.work_start_hour + rng.normal(0, 0.35)
        login_hours = [start_h]
        if rng.random() < 0.75:
            login_hours.append(start_h + rng.uniform(2.5, 4.5))
        if rng.random() < 0.45:
            login_hours.append(start_h + rng.uniform(5.5, 8.5))
        for h in login_hours:
            ts = day + timedelta(hours=float(h), minutes=float(rng.uniform(0, 20)))
            # Occasional typo'd passwords: 1-3 failures, then success.
            if rng.random() < 0.16:
                for k in range(int(rng.integers(1, 4))):
                    self.add_auth(ts - timedelta(minutes=3 - k), u.user_id,
                                  "failure", city, reason="bad_password")
            self.add_auth(ts, u.user_id, "success", city,
                          mfa=bool(rng.random() < 0.94))
        # Web traffic spread across the working day, lognormal sizes.
        n_req = int(rng.poisson(17)) + 4
        for _ in range(n_req):
            ts = day + timedelta(hours=float(start_h + rng.uniform(0, 8.5)))
            domain = rng.choice(self.domains, p=self.domain_p)
            category = LEGIT_DOMAINS[domain][0]
            method = "POST" if rng.random() < 0.22 else "GET"
            bytes_in = rng.lognormal(mean=10.4, sigma=1.1)      # ~33 KB median
            bytes_out = rng.lognormal(mean=9.2, sigma=1.0)      # ~10 KB median
            if method == "POST":
                bytes_out *= rng.uniform(2, 6)
            self.add_proxy(ts, u.user_id, domain, category, bytes_in, bytes_out,
                           method=method,
                           status=int(rng.choice([200, 200, 200, 301, 304, 404])))

    def _baseline_admin(self):
        """Routine directory changes: IT actor, change ticket, office hours."""
        rng = self.rng
        admins = list(self.users[self.users.is_it_admin].user_id)
        for d in range(N_DAYS):
            day = START + timedelta(days=d)
            if day.weekday() >= 5:
                continue
            for _ in range(int(rng.poisson(14))):
                ts = day + timedelta(hours=float(rng.uniform(9, 18)))
                actor = rng.choice(admins)
                target = rng.choice(self.users.user_id.values)
                sensitive = rng.random() < 0.06
                group = rng.choice(SENSITIVE_GROUPS if sensitive else ORDINARY_GROUPS)
                self.add_admin(ts, actor, target, group,
                               f"CHG-{int(rng.integers(10000, 99999))}")

    # -- injected incidents --------------------------------------------------
    def inject_brute_force(self):
        rng = self.rng
        plan = (["loud"] * 4 + ["medium"] * 4 + ["slow_single_ip"] * 2
                + ["distributed_spray"] * 2)
        for kind, user in zip(plan, self.pick_users(len(plan))):
            day = self.random_weekday()
            city = rng.choice(ATTACKER_CITIES)
            t0 = day + timedelta(hours=float(rng.uniform(0.5, 5.5)))  # off hours IST
            if kind == "loud":            # 60-120 failures inside ~12 minutes
                n, span_min, ips = int(rng.integers(60, 121)), 12, [_ip(rng, city)]
            elif kind == "medium":        # 22-40 over ~40 minutes
                n, span_min, ips = int(rng.integers(22, 41)), 40, [_ip(rng, city)]
            elif kind == "slow_single_ip":  # ~3 per 15 min for 3h: no hot window
                n, span_min, ips = 36, 180, [_ip(rng, city)]
            else:                          # spray: few tries per IP, many IPs, 2 days
                n, span_min = 24, 60 * 30
                ips = [_ip(rng, rng.choice(ATTACKER_CITIES)) for _ in range(8)]
            times = sorted(t0 + timedelta(minutes=float(m))
                           for m in rng.uniform(0, span_min, size=n))
            for i, ts in enumerate(times):
                self.add_auth(ts, user, "failure", city, ip=ips[i % len(ips)],
                              mfa=False, device="unknown", reason="bad_password")
            end = times[-1]
            # A third of the loud/medium attacks eventually guess right.
            if kind in ("loud", "medium") and rng.random() < 0.4:
                end = end + timedelta(minutes=4)
                self.add_auth(end, user, "success", city, ip=ips[0],
                              mfa=False, device="unknown")
            self.record_truth("brute_force", user, times[0], end,
                              {"loud": "loud", "medium": "medium"}.get(kind, "subtle"),
                              f"{kind}: {n} failed logins from {len(ips)} IP(s) "
                              f"in {city} over {span_min} min")

    def inject_impossible_travel(self):
        rng = self.rng
        auth = pd.DataFrame(self.auth)
        successes = auth[auth.outcome == "success"]
        plan = ["far_fast"] * 5 + ["medium"] * 4 + ["near_or_slow"] * 3
        for kind, user in zip(plan, self.pick_users(len(plan))):
            rows = successes[successes.user_id == user]
            anchor = rows.iloc[int(rng.integers(5, len(rows) - 5))]
            home = anchor.city
            if kind == "far_fast":
                city = rng.choice(["Frankfurt", "London", "Amsterdam"])
                gap_min = float(rng.uniform(35, 110))
            elif kind == "medium":
                city = rng.choice(["Dubai", "Singapore", "Kathmandu"])
                gap_min = float(rng.uniform(60, 150))
                if city == "Kathmandu":       # shorter hop needs a tighter gap
                    gap_min = float(rng.uniform(25, 45))
            else:
                # Attacker uses a residential proxy in a nearby city, or waits.
                near = {"Delhi": "Jaipur", "Mumbai": "Pune", "Pune": "Mumbai",
                        "Bengaluru": "Chennai", "Chennai": "Bengaluru",
                        "Hyderabad": "Bengaluru", "Kolkata": "Delhi",
                        "Ahmedabad": "Mumbai", "Jaipur": "Delhi", "Kochi": "Bengaluru"}
                city = near.get(home, "Delhi")
                gap_min = float(rng.uniform(150, 320))
            ts = pd.Timestamp(anchor.timestamp) + timedelta(minutes=gap_min)
            self.add_auth(ts.to_pydatetime(), user, "success", city,
                          ip=_ip(rng, city), mfa=False, device="unknown")
            self.record_truth("impossible_travel", user,
                              pd.Timestamp(anchor.timestamp).to_pydatetime(),
                              ts.to_pydatetime(),
                              {"far_fast": "loud", "medium": "medium"}.get(kind, "subtle"),
                              f"{kind}: login in {city} {gap_min:.0f} min after "
                              f"a login in {home}, no MFA, unknown device")

    def inject_privilege_escalation(self):
        rng = self.rng
        admins = list(self.users[self.users.is_it_admin].user_id)
        plan = (["off_hours_no_ticket"] * 4 + ["non_admin_actor"] * 3
                + ["service_account"] * 2 + ["compromised_admin_with_ticket"] * 3)
        targets = self.pick_users(len(plan), exclude_admins=True)
        for kind, target in zip(plan, targets):
            day = self.random_weekday()
            group = rng.choice(SENSITIVE_GROUPS)
            if kind == "off_hours_no_ticket":
                ts = day + timedelta(hours=float(rng.uniform(1, 4.5)))
                actor, ticket = rng.choice(admins), ""
            elif kind == "non_admin_actor":
                ts = day + timedelta(hours=float(rng.uniform(10, 17)))
                actor, ticket = target, ""     # user grants themselves access
            elif kind == "service_account":
                ts = day + timedelta(hours=float(rng.uniform(2, 6)))
                actor, ticket = "svc_backup", ""
            else:
                # The hard case: stolen IT-admin session, a real-looking ticket
                # reference copied from an earlier change, business hours.
                ts = day + timedelta(hours=float(rng.uniform(10, 16)))
                actor = rng.choice(admins)
                ticket = f"CHG-{int(rng.integers(10000, 99999))}"
            self.add_admin(ts, actor, target, group, ticket)
            difficulty = "subtle" if kind == "compromised_admin_with_ticket" else (
                "loud" if kind in ("off_hours_no_ticket", "service_account") else "medium")
            self.record_truth("privilege_escalation", target, ts,
                              ts + timedelta(minutes=5), difficulty,
                              f"{kind}: {actor} added {target} to {group}"
                              f"{' with ticket ' + ticket if ticket else ' with no change ticket'}")

    def inject_beaconing(self):
        rng = self.rng
        plan = (["tight_interval"] * 5 + ["moderate_jitter"] * 4
                + ["heavy_jitter"] * 2 + ["few_beacons"] * 1)
        for i, (kind, user) in enumerate(zip(plan, self.pick_users(len(plan)))):
            day = self.random_weekday()
            domain = f"cdn-{rng.choice(['sync','update','metrics','telemetry'])}-{i:02d}.example"
            if kind == "tight_interval":
                interval, jitter, n = float(rng.choice([300, 600, 900])), 0.03, int(rng.integers(28, 60))
            elif kind == "moderate_jitter":
                interval, jitter, n = float(rng.choice([600, 900, 1200])), 0.18, int(rng.integers(20, 36))
            elif kind == "heavy_jitter":
                interval, jitter, n = 900.0, 0.55, 26
            else:
                interval, jitter, n = 1800.0, 0.05, 9
            t0 = day + timedelta(hours=float(rng.uniform(6, 9)))
            ts, times = t0, []
            for _ in range(n):
                times.append(ts)
                self.add_proxy(ts, user, domain, "uncategorized",
                               bytes_in=rng.uniform(400, 900),
                               bytes_out=rng.uniform(700, 1300), method="POST")
                ts = ts + timedelta(seconds=float(interval * rng.uniform(1 - jitter, 1 + jitter)))
                if ts.date() != day.date():   # keep the episode inside one day
                    break
            self.record_truth("beaconing", user, times[0], times[-1],
                              {"tight_interval": "loud", "moderate_jitter": "medium"}.get(kind, "subtle"),
                              f"{kind}: {len(times)} POSTs to {domain} every "
                              f"~{interval/60:.0f} min (jitter +/-{jitter:.0%}), small uniform payloads")

    def inject_exfiltration(self):
        rng = self.rng
        plan = (["large_spike"] * 5 + ["moderate_spike"] * 4
                + ["low_and_slow"] * 2 + ["small_spike"] * 1)
        mb = 1024 * 1024
        for i, (kind, user) in enumerate(zip(plan, self.pick_users(len(plan)))):
            day = self.random_weekday(hi=N_DAYS - 8)
            domain = rng.choice([f"fileshare-{i:02d}.example",
                                 f"paste-upload-{i:02d}.example",
                                 "drive.google.com"])
            category = "file_sharing" if "example" in domain else "file_storage"
            if kind == "large_spike":
                days, total = [day], rng.uniform(600, 2400) * mb
            elif kind == "moderate_spike":
                days, total = [day], rng.uniform(90, 350) * mb
            elif kind == "small_spike":
                days, total = [day], 38 * mb
            else:                              # ~28 MB/day for 4 days
                days = [day + timedelta(days=k) for k in range(4)]
                total = 112 * mb
            first = last = None
            for d in days:
                per_day = total / len(days)
                n_chunks = int(rng.integers(6, 20))
                t0 = d + timedelta(hours=float(rng.uniform(19, 22.5)))  # after hours
                for c in range(n_chunks):
                    ts = t0 + timedelta(minutes=float(c * rng.uniform(2, 7)))
                    self.add_proxy(ts, user, domain, category,
                                   bytes_in=rng.uniform(1000, 6000),
                                   bytes_out=per_day / n_chunks * rng.uniform(0.7, 1.3),
                                   method="POST")
                    first = first or ts
                    last = ts
            self.record_truth("data_exfiltration", user, first, last,
                              {"large_spike": "loud", "moderate_spike": "medium"}.get(kind, "subtle"),
                              f"{kind}: ~{total/mb:.0f} MB uploaded to {domain} "
                              f"over {len(days)} day(s), after hours")

    # -- benign anomalies (the false-positive fuel) -------------------------
    def benign_anomalies(self):
        rng = self.rng
        mb = 1024 * 1024
        auth = pd.DataFrame(self.auth)
        successes = auth[auth.outcome == "success"]

        # New VPN egress in Singapore that nobody added to the IdP allowlist.
        for user in self.pick_users(6):
            rows = successes[successes.user_id == user]
            anchor = rows.iloc[int(rng.integers(5, len(rows) - 5))]
            ts = (pd.Timestamp(anchor.timestamp)
                  + timedelta(minutes=float(rng.uniform(40, 100)))).to_pydatetime()
            self.add_auth(ts, user, "success", "Singapore",
                          ip=f"128.106.44.{int(rng.integers(200, 215))}", mfa=True)
            self.record_benign("vpn_egress", "impossible_travel", user,
                               pd.Timestamp(anchor.timestamp).to_pydatetime(), ts,
                               "Corporate VPN via new Singapore egress range, MFA passed, known device")

        # Password-reset mornings: a burst of failures, then a clean success.
        for j, user in enumerate(self.pick_users(7)):
            day = self.random_weekday()
            city = self.by_id[user]["home_city"]
            n = int(rng.integers(12, 17)) if j < 4 else int(rng.integers(5, 9))
            t0 = day + timedelta(hours=float(rng.uniform(8.5, 10.5)))
            times = sorted(t0 + timedelta(minutes=float(m))
                           for m in rng.uniform(0, 9, size=n))
            for ts in times:
                self.add_auth(ts, user, "failure", city, reason="bad_password")
            self.add_auth(times[-1] + timedelta(minutes=6), user, "success", city)
            self.record_benign("password_reset", "brute_force", user, times[0],
                               times[-1] + timedelta(minutes=6),
                               f"{n} failed logins from the user's own device/IP, "
                               "then a successful reset + MFA login")

        # Emergency access granted before the paperwork caught up.
        admins = list(self.users[self.users.is_it_admin].user_id)
        for target in self.pick_users(5, exclude_admins=True):
            day = self.random_weekday()
            ts = day + timedelta(hours=float(rng.uniform(10, 17.5)))
            group = rng.choice(SENSITIVE_GROUPS)
            self.add_admin(ts, rng.choice(admins), target, group, "")
            self.record_benign("emergency_grant", "privilege_escalation", target,
                               ts, ts + timedelta(minutes=5),
                               f"IT admin granted {group} during an outage; "
                               "ticket filed retrospectively")

        # A newly rolled-out collaboration app with a regular heartbeat.
        for user in self.pick_users(5):
            day = self.random_weekday()
            ts = day + timedelta(hours=9)
            times = []
            for _ in range(int(rng.integers(24, 34))):
                times.append(ts)
                self.add_proxy(ts, user, "heartbeat.collabapp.example",
                               "collaboration", rng.uniform(300, 700),
                               rng.uniform(300, 800), method="POST")
                ts = ts + timedelta(seconds=float(900 * rng.uniform(0.97, 1.03)))
            self.record_benign("app_telemetry", "beaconing", user, times[0], times[-1],
                               "New collaboration app heartbeat every 15 min, "
                               "not yet on the proxy allowlist")

        # Legitimate bulk uploads: campaign video, client data room, backups.
        bulk = [("Marketing campaign video to client portal", 900, "client-portal.example"),
                ("Quarterly audit pack to external auditor", 420, "auditor-dataroom.example"),
                ("Design source files to agency", 260, "client-portal.example"),
                ("Database backup verification upload", 1400, "backup-vault.example"),
                ("Training recordings to LMS", 180, "lms-upload.example"),
                ("Legal discovery export", 650, "auditor-dataroom.example")]
        for desc, size_mb, domain in bulk:
            user = self.pick_users(1)[0]
            day = self.random_weekday()
            t0 = day + timedelta(hours=float(rng.uniform(10, 16)))
            n = int(rng.integers(8, 18))
            last = t0
            for c in range(n):
                last = t0 + timedelta(minutes=float(c * rng.uniform(2, 6)))
                self.add_proxy(last, user, domain, "file_storage",
                               rng.uniform(1000, 5000),
                               size_mb * mb / n * rng.uniform(0.8, 1.2), method="POST")
            self.record_benign("bulk_legit_upload", "data_exfiltration", user,
                               t0, last, f"{desc} (~{size_mb} MB, business hours)")

    # -- assemble -------------------------------------------------------------
    def run(self):
        self.baseline()
        self.inject_brute_force()
        self.inject_impossible_travel()
        self.inject_privilege_escalation()
        self.inject_beaconing()
        self.inject_exfiltration()
        self.benign_anomalies()

        def finish(rows, sort="timestamp"):
            df = pd.DataFrame(rows)
            df[sort] = pd.to_datetime(df[sort])
            return df.sort_values(sort).reset_index(drop=True)

        auth = finish(self.auth)
        proxy = finish(self.proxy)
        admin = finish(self.admin)
        truth = pd.DataFrame(self.truth)
        benign = pd.DataFrame(self.benign)
        for df in (truth, benign):
            df["start"] = pd.to_datetime(df["start"])
            df["end"] = pd.to_datetime(df["end"])
        meta = {
            "seed": SEED, "start": str(START.date()),
            "end": str((START + timedelta(days=N_DAYS - 1)).date()),
            "days": N_DAYS, "users": int(len(self.users)),
            "it_admins": int(self.users.is_it_admin.sum()),
            "auth_events": int(len(auth)), "proxy_events": int(len(proxy)),
            "admin_events": int(len(admin)),
            "injected_incidents": int(len(truth)),
            "incidents_per_type": truth.type.value_counts().sort_index().to_dict(),
            "incidents_per_difficulty": truth.difficulty.value_counts().to_dict(),
            "benign_anomalies": int(len(benign)),
            "benign_per_kind": benign.kind.value_counts().sort_index().to_dict(),
        }
        return {"users": self.users, "auth": auth, "proxy": proxy,
                "admin": admin, "truth": truth, "benign": benign, "meta": meta}


if __name__ == "__main__":
    out = Generator().run()
    print(json.dumps(out["meta"], indent=2))
