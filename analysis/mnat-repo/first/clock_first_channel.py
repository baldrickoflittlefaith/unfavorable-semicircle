"""The same question for the numbered videos of the first channel: every season cut into runs of 200 titles; first draw of .NET's Random, range 1,000,000.
For each run: the offset between the clock of the program and the time of the file, found on every second title, tested on the others.  Chance is worked out from the window.
  python3 -I clock_first_channel.py PROJECT [window in ms]"""
import csv, sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import clock_titles as C
W = int(sys.argv[2]) if len(sys.argv) > 2 else 20000; S = {}
for r in csv.DictReader(open(sys.argv[1] + "/analysis/videos.csv", encoding="utf-8")):
    if r["series"] == "unnamed" and r["number"].isdigit(): S.setdefault(int(r["season"] or 0), []).append((int(r["time_utc_epoch"]), int(r["number"])))
print("chance per title in the window:", round(W / C.M * C.M / 1e6, 4))
for s in sorted(S):
    R = sorted(S[s]); out = []
    for i in range(0, max(1, len(R) - 100), max(200, len(R) // 6)):
        q = R[i:i + 200]; a, b = q[::2], q[1::2]
        for k in range(3):
            o, w, _ = C.offsets(a, k, 1000000); z, n = C.best(o, w, W); o2, w2, _ = C.offsets(b, k, 1000000); out.append((len(set(w2[(o2 - z) % C.M < W].tolist())) / max(1, len(b)), n / len(a), k + 1, z))
    print(s, len(R), "best held-out", [(round(x[0], 2), round(x[1], 2), x[2], x[3]) for x in sorted(out)[::-1][:3]], flush=True)
