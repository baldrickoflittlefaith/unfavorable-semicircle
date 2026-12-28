"""Has the left side of sound 16 the same course as sound 12? Later addition 3 of CHECKS.txt. After measure.py, from the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/limit-page/course.py WORK > analysis/limit-page/course.txt"""
import sys; sys.path.insert(0, "analysis/limit-page")
from measure import *
W = sys.argv[1]; H = 882; bp = butter(4, [1000, 3000], "band", fs=R, output="sos"); start = {12: 2181.15, 16: 2667.20}
def curve(i, a): x = np.load(f"{W}/s{i}.npy")[:, 0].astype(float); y = sosfiltfilt(bp, x)[int(a * R):][:60 * R]; return dB((y.reshape(-1, H) ** 2).mean(1))
def cut(l): lo, hi = np.percentile(l, [20, 80]) if np.percentile(l, 80) - np.percentile(l, 20) > 20 else (np.percentile(l, 5), np.percentile(l, 95)); return l > (lo + hi) / 2, lo, hi
for rule in ("the rule set beforehand", "added afterwards: 12 dB under the loudest hundredth"):
    print(rule.upper()); o = {}
    for i, a in ((12, 1.0), (16, 2667.20 - (2657.75 - 1))):
        l = curve(i, a); on, lo, hi = cut(l)
        if rule[0] == 'a': hi = np.percentile(l, 99); lo = hi - 24; on = l > hi - 12
        e = np.flatnonzero(np.diff(np.r_[0, on, 0])); q = [list(p) for p in zip(e[::2], e[1::2])]; m = []
        for p in q:
            if m and p[0] - m[-1][1] < 15: m[-1][1] = p[1]
            else: m.append(p)
        m = [p for p in m if p[1] - p[0] >= 15]; o[i] = (l, m); print("sound 12" if i == 12 else "left of 16", f"| low {lo:.0f} dB, high {hi:.0f} dB, line {(lo + hi) / 2:.0f} | bursts, seconds from its start:", "; ".join(f"{p[0] * .02:.2f} to {p[1] * .02:.2f}" for p in m))
    A, B = (np.zeros(3000) for _ in range(2))
    for v, i in ((A, 12), (B, 16)):
        for p in o[i][1]: v[p[0]:p[1]] = 1
    r = np.array([np.corrcoef(A, np.roll(B, -k))[0, 1] for k in range(3000)]); k = int(r.argmax()); s = k if k < 1500 else k - 3000; far = np.array([min(abs(j - k), 3000 - abs(j - k)) > 100 for j in range(3000)])
    print(f"likeness of the two on-off curves {r[k]:.3f} with the second moved by {-s * .02:+.2f} s; best more than 2 s off {r[far].max():.3f}; so the left of 16 follows 12 by {start[16] - start[12] + s * .02:.2f} s")
    if len(o[12][1]) == len(o[16][1]): d = np.array([[q[0] - p[0], q[1] - p[1]] for p, q in zip(o[12][1], o[16][1])]) * .02 - s * .02; print("edges, left of 16 less 12, seconds:", d.round(2).tolist(), "| largest", round(np.abs(d).max(), 2))
