"""detail.py : descriptive, after rate.txt. Pause by pause: the lines near 385.7 and 771.4 Hz on the left; the upper edge on the right; the right side's repeat in each stretch, and where the loop beneath begins and ends."""
from common import *; import json
from scipy.signal import welch
P = json.load(open(W+"place.json")); L = dec(LOCK, 2, 0, 62); Q = [(p, q) for c, p, q in P["pauses"] if q-p > 40000]
def peak(v, lo, hi):
    f = np.arange(lo, hi, .1); t = np.arange(len(v))/SR; w = v*np.hanning(len(v)); z = np.array([abs(np.dot(w, np.exp(-2j*np.pi*g*t))) for g in f]); k = z.argmax(); return round(float(f[k]), 1), round(float(db(z[k]/np.median(z))), 1)
for i, (p, q) in enumerate(Q): print("left, pause", i+1, "lines:", peak(L[p:q, 0], 340, 420), peak(L[p:q, 0], 700, 820), "| same length of own sound 14 s before:", peak(L[p-14*SR:q-14*SR, 0], 340, 420), peak(L[p-14*SR:q-14*SR, 0], 700, 820))
for nm, parts in (("pauses", Q), ("before", [(8*SR, 25*SR)]), ("after", [(36*SR, 58*SR)])):
    a = np.mean([welch(L[p:q, 1], SR, nperseg=9600)[1] for p, q in parts], 0); print("right, upper edge,", nm, "dB at", [(h, round(float(10*np.log10(a[h//5])))) for h in range(270, 375, 10)])
d = bp(L, 15, 320)[::8, 1]; R = SR//8
def rep(p, q):
    v = d[p//8:q//8]; n = len(v); o = []
    for k in range(700, min(n-1200, 5200)): o.append((cor(v[:-k], v[k:]), k*8))
    o.sort(reverse=True); g = []
    for c, k in o:
        if all(abs(k-j) > 400 for _, j in g): g.append((round(c, 3), k))
        if len(g) == 4: break
    return g
for i, (p, q) in enumerate(Q): print("right, repeats in pause", i+1, rep(p, q))
print("right, repeats before, 22 to 23.1 s", rep(22*SR, int(23.1*SR)), "after, 36 to 37.1 s", rep(36*SR, int(37.1*SR)))
n = 35516//8; b = np.zeros(n); c = np.zeros(n)
per = 35516/8
for p, q in Q: i = np.arange(p//8, q//8); j = (i % per).astype(int) % n; np.add.at(b, j, d[i]); np.add.at(c, j, 1)
print("places of the loop never heard in a pause:", int((c == 0).sum()), "of", n); m = b/np.maximum(c, 1); np.save(W+"loop.npy", m)
print("likeness of the right side to that loop, steps of 50 ms (blocks of 100 ms):")
for t0, t1 in ((25.7, 28.6), (33.2, 34.6)): print("  ", t0, [round(cor(d[k:k+600], m[(np.arange(k, k+600) % per).astype(int) % n]), 2) for k in range(int(t0*R), int(t1*R), 300)])
