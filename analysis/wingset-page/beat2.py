"""Do the regular pauses of WINGSET go on after 1:15? Later addition 4 of CHECKS.txt. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/wingset-page/beat2.py > analysis/wingset-page/beat2.txt"""
import sys; sys.path.insert(0, "analysis/wingset-page")
from measure import *
x = snd("WINGSET-*")[:, 0]; l = db(lev(bp(x, 300, 3000))); med = np.median(l[:14100]); sm = np.convolve(l, np.ones(3) / 3, "same") - med
for a, z in ((.3, 75), (75, 122), (122, 141.3)):
    o = []
    for P in np.arange(1.2, 3.2, .001):
        k = np.arange(int((z - a) / P)); t = a + np.arange(0, P, .01); m = sm[np.round((t[:, None] + k * P) * 100).astype(int)].mean(1); i = m.argmin(); o.append((m[i], P, t[i], len(k)))
    o = np.array(o); i = o[:, 0].argmin(); near = abs(o[:, 1] - o[i, 1]) < .02; r = o[~near]; j = r[:, 0].argmin(); q = sm[np.round((o[i, 2] + np.arange(int(o[i, 3])) * o[i, 1]) * 100).astype(int)]
    print(f"{a} to {z} s: best {o[i, 1]:.3f} s, mean {o[i, 0]:.1f} dB, {(q < -10).sum()} of {len(q)} places 10 dB or more below usual, first at {o[i, 2]:.2f} s = {(o[i, 2] - 2.08) / 1.911:.2f} beats of 1.911 s after the middle of the pause at 2.08 s | best more than 0.02 s away: {r[j, 1]:.3f} s, {r[j, 0]:.1f} dB | share of time 10 dB or more below usual {100 * (sm[int(a * 100):int(z * 100)] < -10).mean():.1f}%")
    print("   level at each place:", " ".join(f"{v:.0f}" for v in q))
