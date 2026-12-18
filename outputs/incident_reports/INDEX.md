# Generated triage reports

One draft per alert (78 alerts). The generator never reads the ground-truth labels, so false positives get the same serious report as real incidents — which is the point: an analyst doesn't know which is which yet.

| Alert | Severity | Type | User | First seen | Summary |
|---|---|---|---|---|---|
| [AL-001](AL-001-impossible_travel.md) | high | Impossible travel | user_195 | 2026-03-04 18:31 | user_195 logged in from Bengaluru and Singapore (3,164 km apart) implying 1,939 km/h |
| [AL-002](AL-002-brute_force.md) | critical | Brute force | user_293 | 2026-03-05 09:56 | 14 failed logins for user_293 from 103.41.17.83 (Hyderabad) followed by a success from the same IP |
| [AL-003](AL-003-data_exfiltration.md) | critical | Data exfiltration | user_007 | 2026-03-05 09:57 | user_007 uploaded 2,267 MB on 2026-03-05, 4,290x their median day, mostly to drive.google.com |
| [AL-004](AL-004-impossible_travel.md) | high | Impossible travel | user_016 | 2026-03-05 13:11 | user_016 logged in from Chennai and Frankfurt (7,587 km apart) implying 7,014 km/h |
| [AL-005](AL-005-beaconing.md) | high | Beaconing | user_268 | 2026-03-06 07:11 | user_268 contacted cdn-update-00.example 49 times every ~10 min (interval CV 0.02) |
| [AL-006](AL-006-data_exfiltration.md) | critical | Data exfiltration | user_210 | 2026-03-06 10:52 | user_210 uploaded 862 MB on 2026-03-06, 1,793x their median day, mostly to drive.google.com |
| [AL-007](AL-007-impossible_travel.md) | high | Impossible travel | user_086 | 2026-03-06 16:22 | user_086 logged in from Bengaluru and Frankfurt (7,406 km apart) implying 5,696 km/h |
| [AL-008](AL-008-privilege_escalation.md) | critical | Privilege escalation | user_032 | 2026-03-09 05:39 | svc_backup added user_032 to Backup Operators: no change ticket, actor svc_backup is not an IT admin, off hours (05:39) |
| [AL-009](AL-009-data_exfiltration.md) | critical | Data exfiltration | user_002 | 2026-03-09 09:15 | user_002 uploaded 1,429 MB on 2026-03-09, 3,238x their median day, mostly to backup-vault.example |
| [AL-010](AL-010-impossible_travel.md) | medium | Impossible travel | user_038 | 2026-03-09 11:59 | user_038 logged in from Bengaluru and Hyderabad (501 km apart) implying 879 km/h |
| [AL-011](AL-011-privilege_escalation.md) | critical | Privilege escalation | user_174 | 2026-03-09 14:35 | user_174 added user_174 to Enterprise Admins: no change ticket, actor user_174 is not an IT admin, self-grant |
| [AL-012](AL-012-privilege_escalation.md) | critical | Privilege escalation | user_068 | 2026-03-10 02:18 | user_030 added user_068 to Server Operators: no change ticket, off hours (02:18) |
| [AL-013](AL-013-privilege_escalation.md) | critical | Privilege escalation | user_155 | 2026-03-10 03:00 | user_057 added user_155 to Server Operators: no change ticket, off hours (03:00) |
| [AL-014](AL-014-brute_force.md) | critical | Brute force | user_256 | 2026-03-10 03:25 | 30 failed logins for user_256 from 185.220.101.24 (Frankfurt) followed by a success from the same IP |
| [AL-015](AL-015-privilege_escalation.md) | high | Privilege escalation | user_130 | 2026-03-10 15:20 | user_231 added user_130 to Server Operators: no change ticket |
| [AL-016](AL-016-brute_force.md) | critical | Brute force | user_182 | 2026-03-11 02:14 | 69 failed logins for user_182 from 185.220.101.94 (Frankfurt) followed by a success from the same IP |
| [AL-017](AL-017-impossible_travel.md) | medium | Impossible travel | user_182 | 2026-03-11 02:30 | user_182 logged in from Frankfurt and Ahmedabad (6,223 km apart) implying 992 km/h |
| [AL-018](AL-018-brute_force.md) | critical | Brute force | user_036 | 2026-03-11 03:42 | 93 failed logins for user_036 from 185.244.72.135 (Amsterdam) followed by a success from the same IP |
| [AL-019](AL-019-impossible_travel.md) | medium | Impossible travel | user_036 | 2026-03-11 03:57 | user_036 logged in from Amsterdam and Delhi (6,357 km apart) implying 985 km/h |
| [AL-020](AL-020-beaconing.md) | high | Beaconing | user_134 | 2026-03-11 08:14 | user_134 contacted cdn-sync-06.example 26 times every ~14 min (interval CV 0.10) |
| [AL-021](AL-021-beaconing.md) | medium | Beaconing | user_264 | 2026-03-11 09:00 | user_264 contacted heartbeat.collabapp.example 29 times every ~15 min (interval CV 0.02) |
| [AL-022](AL-022-impossible_travel.md) | high | Impossible travel | user_035 | 2026-03-11 09:58 | user_035 logged in from Bengaluru and Singapore (3,164 km apart) implying 1,531 km/h |
| [AL-023](AL-023-privilege_escalation.md) | high | Privilege escalation | user_021 | 2026-03-11 12:00 | user_271 added user_021 to Cloud Global Admins: no change ticket |
| [AL-024](AL-024-data_exfiltration.md) | critical | Data exfiltration | user_180 | 2026-03-11 13:22 | user_180 uploaded 874 MB on 2026-03-11, 1,648x their median day, mostly to client-portal.example |
| [AL-025](AL-025-beaconing.md) | high | Beaconing | user_287 | 2026-03-12 08:00 | user_287 contacted cdn-update-07.example 32 times every ~15 min (interval CV 0.11) |
| [AL-026](AL-026-data_exfiltration.md) | high | Data exfiltration | user_056 | 2026-03-12 09:51 | user_056 uploaded 184 MB on 2026-03-12, 410x their median day, mostly to lms-upload.example |
| [AL-027](AL-027-data_exfiltration.md) | high | Data exfiltration | user_050 | 2026-03-12 10:07 | user_050 uploaded 351 MB on 2026-03-12, 761x their median day, mostly to drive.google.com |
| [AL-028](AL-028-impossible_travel.md) | medium | Impossible travel | user_001 | 2026-03-12 10:24 | user_001 logged in from Bengaluru and Singapore (3,164 km apart) implying 2,471 km/h |
| [AL-029](AL-029-privilege_escalation.md) | critical | Privilege escalation | user_234 | 2026-03-12 14:26 | user_234 added user_234 to Enterprise Admins: no change ticket, actor user_234 is not an IT admin, self-grant |
| [AL-030](AL-030-brute_force.md) | medium | Brute force | user_013 | 2026-03-13 02:15 | 36 failed logins for user_013 from 185.220.101.103 (Frankfurt) |
| [AL-031](AL-031-beaconing.md) | medium | Beaconing | user_025 | 2026-03-13 09:00 | user_025 contacted heartbeat.collabapp.example 32 times every ~15 min (interval CV 0.02) |
| [AL-032](AL-032-data_exfiltration.md) | critical | Data exfiltration | user_186 | 2026-03-16 11:22 | user_186 uploaded 662 MB on 2026-03-16, 1,140x their median day, mostly to paste-upload-00.example |
| [AL-033](AL-033-privilege_escalation.md) | high | Privilege escalation | user_141 | 2026-03-16 16:12 | user_057 added user_141 to Server Operators: no change ticket |
| [AL-034](AL-034-beaconing.md) | high | Beaconing | user_281 | 2026-03-17 07:25 | user_281 contacted cdn-telemetry-08.example 31 times every ~20 min (interval CV 0.11) |
| [AL-035](AL-035-data_exfiltration.md) | high | Data exfiltration | user_260 | 2026-03-17 11:23 | user_260 uploaded 182 MB on 2026-03-17, 305x their median day, mostly to fileshare-05.example |
| [AL-036](AL-036-beaconing.md) | high | Beaconing | user_021 | 2026-03-18 07:42 | user_021 contacted cdn-sync-05.example 28 times every ~19 min (interval CV 0.13) |
| [AL-037](AL-037-impossible_travel.md) | medium | Impossible travel | user_014 | 2026-03-18 10:14 | user_014 logged in from Pune and Singapore (3,784 km apart) implying 2,402 km/h |
| [AL-038](AL-038-beaconing.md) | high | Beaconing | user_075 | 2026-03-19 07:43 | user_075 contacted cdn-telemetry-03.example 47 times every ~15 min (interval CV 0.02) |
| [AL-039](AL-039-brute_force.md) | critical | Brute force | user_215 | 2026-03-20 03:50 | 37 failed logins for user_215 from 185.86.151.69 (London) followed by a success from the same IP |
| [AL-040](AL-040-impossible_travel.md) | medium | Impossible travel | user_215 | 2026-03-20 04:33 | user_215 logged in from London and Ahmedabad (6,844 km apart) implying 1,753 km/h |
| [AL-041](AL-041-beaconing.md) | high | Beaconing | user_214 | 2026-03-20 08:12 | user_214 contacted cdn-metrics-04.example 56 times every ~15 min (interval CV 0.02) |
| [AL-042](AL-042-impossible_travel.md) | high | Impossible travel | user_109 | 2026-03-20 10:05 | user_109 logged in from Delhi and Kathmandu (801 km apart) implying 1,128 km/h |
| [AL-043](AL-043-data_exfiltration.md) | high | Data exfiltration | user_145 | 2026-03-20 11:33 | user_145 uploaded 261 MB on 2026-03-20, 454x their median day, mostly to client-portal.example |
| [AL-044](AL-044-impossible_travel.md) | medium | Impossible travel | user_224 | 2026-03-20 13:30 | user_224 logged in from Hyderabad and Singapore (3,293 km apart) implying 4,666 km/h |
| [AL-045](AL-045-privilege_escalation.md) | critical | Privilege escalation | user_226 | 2026-03-23 02:48 | user_024 added user_226 to Cloud Global Admins: no change ticket, off hours (02:48) |
| [AL-046](AL-046-beaconing.md) | high | Beaconing | user_155 | 2026-03-23 08:48 | user_155 contacted cdn-sync-02.example 29 times every ~10 min (interval CV 0.02) |
| [AL-047](AL-047-beaconing.md) | medium | Beaconing | user_024 | 2026-03-23 09:00 | user_024 contacted heartbeat.collabapp.example 27 times every ~15 min (interval CV 0.02) |
| [AL-048](AL-048-data_exfiltration.md) | high | Data exfiltration | user_187 | 2026-03-25 11:13 | user_187 uploaded 216 MB on 2026-03-25, 425x their median day, mostly to fileshare-08.example |
| [AL-049](AL-049-impossible_travel.md) | high | Impossible travel | user_216 | 2026-03-26 08:56 | user_216 logged in from Bengaluru and Amsterdam (7,697 km apart) implying 7,962 km/h |
| [AL-050](AL-050-privilege_escalation.md) | high | Privilege escalation | user_155 | 2026-03-26 12:23 | user_195 added user_155 to Cloud Global Admins: no change ticket |
| [AL-051](AL-051-privilege_escalation.md) | critical | Privilege escalation | user_066 | 2026-03-26 15:34 | user_066 added user_066 to Domain Admins: no change ticket, actor user_066 is not an IT admin, self-grant |
| [AL-052](AL-052-impossible_travel.md) | medium | Impossible travel | user_291 | 2026-03-26 17:14 | user_291 logged in from Mumbai and Singapore (3,904 km apart) implying 3,528 km/h |
| [AL-053](AL-053-brute_force.md) | critical | Brute force | user_092 | 2026-03-27 04:00 | 101 failed logins for user_092 from 185.86.151.226 (London) followed by a success from the same IP |
| [AL-054](AL-054-impossible_travel.md) | medium | Impossible travel | user_092 | 2026-03-27 04:16 | user_092 logged in from London and Pune (7,306 km apart) implying 1,268 km/h |
| [AL-055](AL-055-privilege_escalation.md) | critical | Privilege escalation | user_162 | 2026-03-27 04:58 | svc_backup added user_162 to Backup Operators: no change ticket, actor svc_backup is not an IT admin, off hours (04:58) |
| [AL-056](AL-056-impossible_travel.md) | medium | Impossible travel | user_160 | 2026-03-29 08:32 | user_160 logged in from Mumbai and Singapore (3,904 km apart) implying 3,333 km/h |
| [AL-057](AL-057-beaconing.md) | medium | Beaconing | user_104 | 2026-03-30 09:00 | user_104 contacted heartbeat.collabapp.example 28 times every ~15 min (interval CV 0.02) |
| [AL-058](AL-058-data_exfiltration.md) | critical | Data exfiltration | user_014 | 2026-03-30 09:33 | user_014 uploaded 745 MB on 2026-03-30, 1,507x their median day, mostly to paste-upload-03.example |
| [AL-059](AL-059-privilege_escalation.md) | critical | Privilege escalation | user_214 | 2026-03-31 02:20 | user_167 added user_214 to Enterprise Admins: no change ticket, off hours (02:20) |
| [AL-060](AL-060-impossible_travel.md) | high | Impossible travel | user_024 | 2026-03-31 09:25 | user_024 logged in from Delhi and Frankfurt (6,116 km apart) implying 7,440 km/h |
| [AL-061](AL-061-impossible_travel.md) | high | Impossible travel | user_116 | 2026-03-31 13:39 | user_116 logged in from Delhi and Amsterdam (6,357 km apart) implying 4,574 km/h |
| [AL-062](AL-062-brute_force.md) | critical | Brute force | user_027 | 2026-04-01 08:59 | 12 failed logins for user_027 from 103.27.9.155 (Mumbai) followed by a success from the same IP |
| [AL-063](AL-063-data_exfiltration.md) | critical | Data exfiltration | user_191 | 2026-04-01 09:19 | user_191 uploaded 657 MB on 2026-04-01, 1,183x their median day, mostly to auditor-dataroom.example |
| [AL-064](AL-064-impossible_travel.md) | medium | Impossible travel | user_024 | 2026-04-01 09:30 | user_024 logged in from Delhi and Singapore (4,142 km apart) implying 2,685 km/h |
| [AL-065](AL-065-data_exfiltration.md) | high | Data exfiltration | user_054 | 2026-04-01 11:47 | user_054 uploaded 423 MB on 2026-04-01, 737x their median day, mostly to auditor-dataroom.example |
| [AL-066](AL-066-brute_force.md) | critical | Brute force | user_241 | 2026-04-02 08:34 | 12 failed logins for user_241 from 103.48.22.160 (Pune) followed by a success from the same IP |
| [AL-067](AL-067-data_exfiltration.md) | high | Data exfiltration | user_253 | 2026-04-02 10:53 | user_253 uploaded 270 MB on 2026-04-02, 604x their median day, mostly to paste-upload-06.example |
| [AL-068](AL-068-impossible_travel.md) | high | Impossible travel | user_096 | 2026-04-02 13:13 | user_096 logged in from Hyderabad and Kathmandu (1,344 km apart) implying 2,486 km/h |
| [AL-069](AL-069-data_exfiltration.md) | critical | Data exfiltration | user_121 | 2026-04-03 09:06 | user_121 uploaded 648 MB on 2026-04-03, 1,311x their median day, mostly to drive.google.com |
| [AL-070](AL-070-brute_force.md) | critical | Brute force | user_275 | 2026-04-03 10:18 | 16 failed logins for user_275 from 103.72.56.220 (Kochi) followed by a success from the same IP |
| [AL-071](AL-071-beaconing.md) | high | Beaconing | user_163 | 2026-04-06 07:23 | user_163 contacted cdn-telemetry-01.example 54 times every ~15 min (interval CV 0.02) |
| [AL-072](AL-072-brute_force.md) | critical | Brute force | user_235 | 2026-04-07 00:34 | 30 failed logins for user_235 from 185.86.151.13 (London) followed by a success from the same IP |
| [AL-073](AL-073-impossible_travel.md) | medium | Impossible travel | user_235 | 2026-04-07 01:16 | user_235 logged in from London and Ahmedabad (6,844 km apart) implying 823 km/h |
| [AL-074](AL-074-brute_force.md) | medium | Brute force | user_053 | 2026-04-08 03:23 | 28 failed logins for user_053 from 185.220.101.238 (Frankfurt) |
| [AL-075](AL-075-brute_force.md) | medium | Brute force | user_220 | 2026-04-08 04:28 | 36 failed logins for user_220 from 185.86.151.68 (London) |
| [AL-076](AL-076-beaconing.md) | medium | Beaconing | user_172 | 2026-04-09 09:00 | user_172 contacted heartbeat.collabapp.example 32 times every ~15 min (interval CV 0.02) |
| [AL-077](AL-077-brute_force.md) | high | Brute force | user_255 | 2026-04-10 04:02 | 98 failed logins for user_255 from 185.220.101.234 (Frankfurt) |
| [AL-078](AL-078-privilege_escalation.md) | high | Privilege escalation | user_157 | 2026-04-10 15:41 | user_030 added user_157 to Cloud Global Admins: no change ticket |
