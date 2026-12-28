"""speeds_report.py READINGS.json : how sharply does the best speed tell a slowed reading?"""
import json, sys, numpy as np
R = json.load(open(sys.argv[1])); q = lambda v: np.round(np.percentile(v, [5, 25, 50, 75, 95]), 2).tolist(); allp = []
for k in "AB":
    a = np.array([r[k + "1.0"][0] for r in R]); b = np.array([r[k + "1.25"][0] for r in R]); ld = np.array([max(r[k + "1.0"][1]) for r in R]); allp += a.tolist()
    gain = np.array([max(r[k + "1.0"][1]) / max(1, r[k + "1.0"][1][2]) for r in R]); print("distortion %s, %d readings: f* at the posted speed, 5 25 50 75 95 %%: %s; in 0.85 to 1.18: %d; slowed 1.25 times first: %s; at least 1.12 times higher: %d; f* of 1.43 or more at the posted speed: %d; best speed over speed 1 in lead: 1.9 times or more in %d" % (k, len(R), q(a), ((a >= .85) & (a <= 1.18)).sum(), q(b), (b / a >= 1.12).sum(), (a >= 1.43).sum(), (gain >= 1.9).sum()))
rt = np.array([r["rate"] for r in R]); a = np.array([(r["A1.0"][0] + r["B1.0"][0]) / 2 for r in R]); print("words a second against f*: likeness %.2f; slowest third f* %.2f, fastest third %.2f" % (np.corrcoef(rt, a)[0, 1], np.median(a[rt <= np.percentile(rt, 33)]), np.median(a[rt >= np.percentile(rt, 67)])))
