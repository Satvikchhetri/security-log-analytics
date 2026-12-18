# The same detections in Splunk SPL

I triaged Splunk alerts during my iSOFT internship, so I wanted to check
that nothing in this project depends on pandas. Each Python detector maps to
a search you'd actually schedule in Splunk, and writing them side by side was
useful in both directions: SPL makes the windowing obvious, and Python makes
the scoring possible.

Field names below follow this project's CSVs (`user_id`, `source_ip`,
`bytes_out` …). In a real deployment they'd be CIM-normalised first —
`Authentication` and `Web` data models, with `user`, `src`, `dest`,
`bytes_out` — and the searches would run against `tstats` where possible,
because raw `index=` searches over 45 days of proxy data get expensive fast.
The logic wouldn't change.

> **A note on honesty:** these searches are written and checked for syntax
> and logic, but I didn't run them against a Splunk instance for this
> project, so treat the haversine search in particular as a starting point
> you'd validate on your own data. The Python is the version that produced
> the numbers in the README.

## 1. Brute force

The short window is the classic Splunk pattern. `bin` gives fixed buckets,
which has a known blind spot — an attack that straddles a bucket boundary
can split its count in two — so the production version should either use a
sliding `streamstats time_window` or run the search more often than the
window length.

```spl
index=auth event=login_failure
| bin _time span=10m
| stats count AS failures, dc(device_id) AS devices,
        earliest(_time) AS first_seen, latest(_time) AS last_seen,
        values(city) AS cities
        BY _time, user_id, source_ip
| where failures >= 10
| sort - failures
```

The slow-attack window is the same search with a longer span, and it's the
one that caught the 3-attempts-per-15-minutes cases in this dataset:

```spl
index=auth event=login_failure
| bin _time span=6h
| stats count AS failures BY _time, user_id, source_ip
| where failures >= 25
```

Did anything succeed afterwards? That's the question that sets severity, and
it's a `join` (or better, a single pass with `stats` over both outcomes):

```spl
index=auth
| eval is_failure = if(event="login_failure", 1, 0),
       is_success = if(event="login_success", 1, 0)
| bin _time span=6h
| stats sum(is_failure) AS failures, sum(is_success) AS successes,
        values(device_id) AS devices
        BY _time, user_id, source_ip
| where failures >= 25 OR (failures >= 10 AND successes > 0)
| eval severity = if(successes > 0, "critical",
                  if(failures >= 40, "high", "medium"))
```

**What SPL doesn't fix:** the distributed spray this project missed — 24
attempts across 8 IPs over 30 hours. Grouping by `user_id` alone would catch
it and also flag every user who mistypes a password on three devices. The
usual answer is a second search grouped by user with a distinct-IP floor:

```spl
index=auth event=login_failure
| bin _time span=24h
| stats count AS failures, dc(source_ip) AS source_ips, dc(city) AS cities
        BY _time, user_id
| where failures >= 15 AND source_ips >= 4
```

## 2. Impossible travel

`streamstats` with `current=f` is how you get the previous login for the same
user; after that it's haversine arithmetic in `eval`. Splunk's `eval` has
`sin`, `cos`, `asin`, `sqrt` and `pi()`, and they all take radians.

```spl
index=auth event=login_success
| sort 0 user_id, _time
| streamstats current=f window=1
      last(_time) AS prev_time, last(city) AS prev_city,
      last(latitude) AS prev_lat, last(longitude) AS prev_lon,
      last(source_ip) AS prev_ip
      BY user_id
| where isnotnull(prev_time) AND city != prev_city
| eval dlat = (latitude - prev_lat) * pi() / 180,
       dlon = (longitude - prev_lon) * pi() / 180,
       a = pow(sin(dlat/2), 2)
         + cos(prev_lat * pi()/180) * cos(latitude * pi()/180) * pow(sin(dlon/2), 2),
       distance_km = 2 * 6371 * asin(sqrt(a)),
       hours = (_time - prev_time) / 3600,
       speed_kmh = distance_km / hours
| where distance_km >= 400 AND speed_kmh >= 800
| table _time, user_id, prev_city, city, prev_ip, source_ip,
        distance_km, hours, speed_kmh, mfa_used, device_id
```

In practice you'd enrich with `iplocation` rather than trusting coordinates
in the log, and you'd add the lookup this project is missing — the one whose
absence caused six of the eleven false positives:

```spl
| lookup vpn_egress_ranges.csv cidr AS source_ip OUTPUT gateway_name
| where isnull(gateway_name)
```

## 3. Privilege escalation

The simplest of the five, and the one where the detection is really a process
control wearing a search as a hat.

```spl
index=admin action=group_add
      (group_name="Domain Admins" OR group_name="Enterprise Admins"
       OR group_name="Server Operators" OR group_name="Backup Operators"
       OR group_name="Cloud Global Admins")
| lookup it_admins.csv user_id AS actor_id OUTPUT is_it_admin
| eval hour = tonumber(strftime(_time, "%H")),
       no_ticket = if(isnull(ticket_id) OR ticket_id="", 1, 0),
       non_admin = if(isnull(is_it_admin), 1, 0),
       self_grant = if(actor_id = target_user, 1, 0),
       off_hours = if(hour < 7 OR hour >= 21, 1, 0),
       reasons = no_ticket + non_admin + self_grant + off_hours
| where reasons > 0
| eval severity = if(reasons >= 2, "critical", "high")
| table _time, actor_id, target_user, group_name, ticket_id, reasons, severity
```

The three cases this project missed would sail through this search too: a
real IT admin, business hours, a plausible ticket reference. Catching those
needs the ticket itself joined in from the ITSM tool, so the search can ask
whether `CHG-99269` actually names this user and this group.

## 4. Beaconing

Inter-arrival regularity is a `streamstats` gap followed by `stdev/avg`.
This is the search where SPL is genuinely pleasant.

```spl
index=proxy
| sort 0 user_id, domain, _time
| streamstats current=f window=1 last(_time) AS prev_time BY user_id, domain
| eval gap_s = _time - prev_time,
       day = strftime(_time, "%Y-%m-%d")
| where gap_s > 0
| stats count AS gaps, avg(gap_s) AS mean_gap, stdev(gap_s) AS sd_gap,
        median(gap_s) AS median_gap, avg(bytes_out) AS mean_bytes_out,
        values(category) AS category
        BY day, user_id, domain
| eval requests = gaps + 1, cv = sd_gap / mean_gap
| where requests >= 16 AND cv <= 0.20
        AND median_gap >= 60 AND median_gap <= 3600
| sort cv
```

Add prevalence before you schedule it, or the first app rollout will bury
you — that's exactly where this project's five beaconing false positives came
from:

```spl
| eventstats dc(user_id) AS hosts_contacting_domain BY domain
| where hosts_contacting_domain <= 3
```

## 5. Data exfiltration

Two passes: daily totals per user, then each user's own median joined back
with `eventstats`. Splunk has `median()` but no MAD function, so the robust
z-score from the Python becomes a second `eventstats` over absolute
deviations.

```spl
index=proxy
| bin _time span=1d
| stats sum(bytes_out) AS bytes_out, count AS requests,
        dc(domain) AS domains BY _time, user_id
| eventstats median(bytes_out) AS median_day BY user_id
| eval deviation = abs(bytes_out - median_day)
| eventstats median(deviation) AS mad BY user_id
| eval robust_z = 0.6745 * (bytes_out - median_day) / mad,
       multiple = bytes_out / median_day,
       mb_out = round(bytes_out / 1024 / 1024, 1)
| where bytes_out >= 52428800 AND multiple >= 8 AND robust_z >= 6
| sort - mb_out
```

One caveat worth knowing: `eventstats median(...) BY user_id` computes the
median over the search window, including the day you're judging. Median and
MAD barely move for one outlier, which is why they're the right statistics
here, but a scheduled version should build the baseline in a summary index
from the trailing 30 days and exclude today.

## The Isolation Forest, in Splunk terms

There's no honest SPL one-liner for it. The equivalent is the Machine
Learning Toolkit: build the same user-day feature table with `stats`, then
`| fit DensityFunction ...` or a `DBSCAN`/isolation-forest implementation
from the MLTK algorithms, and score with `| apply`. The feature table itself
is very Splunk-shaped, though:

```spl
(index=auth OR index=proxy)
| bin _time span=1d
| stats count(eval(event="login_failure")) AS failed_logins,
        dc(city) AS distinct_cities,
        dc(domain) AS distinct_domains,
        sum(bytes_out) AS bytes_out,
        count(eval(category="uncategorized")) AS uncategorized_requests
        BY _time, user_id
```

That's also the argument for doing this part in Python: once the features
exist, iterating on the model is far faster outside the search head, and you
can score it against labels instead of eyeballing a chart.
