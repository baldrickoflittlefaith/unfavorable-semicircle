"""First channel again, without trusting the upload times: if the titles were made one after another by .NET's Random started from the clock, the start values of neighbours differ by a typical step.
All differences of the possible start values of neighbouring titles, counted in windows of one second up to 200 s; chance gives a few per pair.  A true rule gives about 1,000 per pair, as the control shows.   python3 -I clock_steps.py PROJECT"""
import csv, sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import clock_titles as C
S = {}
for r in csv.DictReader(open(sys.argv[1] + "/analysis/videos.csv", encoding="utf-8")):
    if r["series"] == "unnamed" and r["number"].isdigit(): S.setdefault(int(r["season"] or 0), []).append((int(r["time_utc_epoch"]), int(r["number"])))
S = {s: [n for _, n in sorted(v)] for s, v in S.items()}; T = {}
for r in C.rows(sys.argv[1]): T.setdefault(r[1], None)
S[410] = list(T); LIM = 200000
for k in (0, 1):
    A, B, _ = C.linear(k); inv = pow(A, -1, C.M)
    def seeds(n): r = np.arange(-(-n * C.M // 1000000), -(-(n + 1) * C.M // 1000000), dtype=object); return np.sort(np.array((r - B) % C.M * inv % C.M, np.int64))
    for s, v in sorted(S.items()):
        v = v[:3000]; h = np.zeros(2 * LIM // 1000 + 1); q = [seeds(n) for n in v]
        for a, b in zip(q, q[1:]):
            i, j = np.searchsorted(b, a - LIM), np.searchsorted(b, a + LIM)
            for x, lo, hi in zip(a, i, j):
                for y in b[lo:hi]: h[(y - x + LIM) // 1000] += 1
        h = h[1:-1]; print("draw", k + 1, "season", s if s != 410 else "10 April (control)", len(v), "titles; fullest window at %d s: %.1f differences per pair of neighbours" % (h.argmax() - 199, h.max() / max(1, len(v) - 1)), flush=True)
