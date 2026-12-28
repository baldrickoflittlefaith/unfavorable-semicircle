#!/usr/bin/env python3
"""A tweet that was posted and deleted leaves the account's count as if it had never gone up. How much time was there for that in SECOND?
Run from the project folder: python3 -I analysis/twitter-pages/deletion_window.py > analysis/twitter-pages/deletion_window.txt"""
import calendar, glob, json, os, re, time
R = []
for f in glob.glob("sources/web-finds/twitter-wayback/*unfavorablesemi_status*.json"):
    j = json.load(open(f)); m = re.match(r"♐(SECOND|STRAND) (\d+)", j["text"]); s = os.path.basename(f)[:14]
    R.append((((int(j["id_str"]) >> 22) + 1288834974657) / 1000, calendar.timegm(time.strptime(s, "%Y%m%d%H%M%S")), m[1], int(m[2]), j["user"]["statuses_count"]))
R.sort(); d = sorted(c - t for t, c, *_ in R); print(len(R), "saved tweets; seconds from posting to saving: least", round(d[0], 1), "median", round(d[len(d) // 2], 1), "most", round(d[-1], 1))
K = {1: [82, 249, 623, 847], 2: [38, 48, 117, 218, 981, 1060, 1191, 1608, 1749, 1873]}
S = [r for r in R if r[2] == "SECOND"]; run, runs, p = 1, [], -1
for r in S:
    if r[3] < p: run = 2
    runs.append(run); p = r[3]
base = 941
print("run, skipped number, last saved tweet before it, first saved after it, minutes from the skipped turn (39 s a number, from the tweet after) to that saving, count short by, expected")
for u in (1, 2):
    for k in K[u]:
        a = [r for r, q in zip(S, runs) if q == u and r[3] > k]; b = [r for r, q in zip(S, runs) if q == u and r[3] < k]
        if not a: print(u, k, "no saved tweet after it in this run; the next is number 210 of the second run, about", round((926 - k + 211) * 39 / 60 + 1), "minutes later"); continue
        r = a[0]; miss = (18 if u == 1 else base) + r[3] + 1 - r[4]; print(u, k, b[-1][3] if b else None, r[3], round((r[1] - r[0]) / 60 + (r[3] - k) * 39 / 60, 1), miss, sum(x < r[3] for x in K[u]))
r = [x for x, q in zip(S, runs) if q == 2 and x[3] == 3603][0]; print(f"2 the fifteenth, between 3540 and 3603: at most {(r[1] - r[0]) / 60 + 62 * 39 / 60:.1f} minutes")
