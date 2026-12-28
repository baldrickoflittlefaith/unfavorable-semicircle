"""line.py BYTES LIBCEF SHOTCUT_WEBKIT [OTHER_LIBCEF ...]: the full test. Each stretch of BRINE on its ONE line (place in file less place in video), blocks of 4,096 and 256; change-over between two lines by least error; joins; share explained.
Controls: the same line in the file reversed and 5,000 bytes further on; other builds, each at the best single line of their own, found over the whole file. python3 -B with scipy; files are read as bytes only."""
import sys, numpy as np
from scipy.signal import oaconvolve
D = sys.argv[1]; C, Q = (np.fromfile(f, "u1").astype("f8") for f in sys.argv[2:4]); F = {"libcef": C, "Qt5WebKit": Q}; N = 900000; c = "libcef"; q = "Qt5WebKit"
L = {0: [(c, 51978222), (c, 31993865), (q, 24156250)], 1: [(c, 27080441)], 2: [(c, 13737020)], 3: [(c, 20851881), (c, 51078222)], 4: [(q, 5507101), (q, 27115186)], 5: [(c, 34086574), (c, 2486309)], 6: [(c, 40034033)], 7: [(c, 17535455)], 8: [(c, 30309254)], 9: [(q, 15453902), (c, 48521770)], 10: [(c, 23381223), (q, 12920661)], 11: [(c, 3386309), (c, 38234033)], 12: [(q, 6243861), (c, 19951881)], 13: [(c, 403781), (c, 7148503)], 15: [(q, 11410230), (c, 5383697)]}
def lk(a, b, w):
    n = len(a)//w*w; x, y = a[:n].reshape(-1, w), b[:n].reshape(-1, w); k = y.std(1) > 8; x, y = x-x.mean(1, keepdims=True), y-y.mean(1, keepdims=True); return ((x*y).sum(1)/np.sqrt((x*x).sum(1)*(y*y).sum(1)+1e-9))[k]
def take(f, l):
    r = np.full(N, np.nan); a, b = max(0, -l), min(N, len(f)-l); r[a:b] = f[a+l:b+l]; return r
S = []; ex = {c: 0, q: 0}; good = tot = 0
for n, ls in L.items():
    u = np.load(f"{D}/{n}.npy")[:N].astype("f8"); T = [take(F[k], l) for k, l in ls]; E = [np.nan_to_num(np.minimum(abs(u-t), 60), nan=60) for t in T]; cut = [192]
    for i in range(len(ls)-1):
        d = np.cumsum(E[i]-E[i+1]); a = cut[-1]; cut.append(a+int(np.argmin(d[a:]))+1)
    cut.append(N)
    for i, (k, l) in enumerate(ls):
        a, b = cut[i], cut[i+1]; q4, q2 = lk(u[a:b], T[i][a:b], 4096), lk(u[a:b], T[i][a:b], 256); f = F[k]; m = min(b, len(f)-l-5000); far = lk(u[a:m], f[a+l+5000:m+l+5000], 4096); rv = lk(u[a:b], f[::-1][a+l:b+l], 4096); S.append((n, k, a, b, l)); ex[k] += b-a; tot += b-a; al = u[a:b][:(b-a)//256*256]; good += int((q2 >= .8).sum())
        e = u[a:b]-T[i][a:b]
        print(f"BRINE {n:2d} | {a:6d} to {b:6d} ({a/5000:6.2f} to {b/5000:6.2f} s) = {k:9s} {a+l:9d} to {b+l:9d} | blocks of 4,096 at 0.9: {np.mean(q4>=.9)*100:5.1f}% of {len(q4)}, middle {np.median(q4):.3f}, least {q4.min():.3f} | of 256 at 0.8: {np.mean(q2>=.8)*100:5.1f}%, middle {np.median(q2):.3f} | reversed {np.max(rv):.2f} at most, 5,000 on {np.median(far):.2f} | error {np.median(abs(e-np.median(e))):.1f}", flush=True)
    
print("\nlibcef", ex[c], "values =", round(ex[c]/135000, 1), "%; Qt5WebKit", ex[q], "=", round(ex[q]/135000, 1), "%; both", round(tot/135000, 1), "% of 15 x 900,000")
for k in F:
    m = np.zeros(len(F[k]), bool)
    for n, kk, a, b, l in S:
        if kk == k: m[a+l:b+l] = 1
    print(k, "file covered:", int(m.sum()), "of", len(m), "=", round(m.mean()*100, 1), "%; played twice:", ex[k]-int(m.sum()))
print("\nJOINS: a video that begins (value 0) where another ends (value 900,000)")
for a in S:
    for b in S:
        if a[1] == b[1] and a[0] != b[0] and a[3] == N and b[2] == 192: 
            g = b[4]-(a[4]+N)
            if abs(g) < 5000 or (g % N == 0): print(f"BRINE {a[0]} ends at {a[4]+N}, BRINE {b[0]} begins at {b[4]}: difference {g} bytes = {g/N:.3f} videos")
for f in sys.argv[4:]:
    x = np.fromfile(f, "u1").astype("f8"); 
    for n in (5, 6, 8):
        u = np.load(f"{D}/{n}.npy")[:N].astype("f8"); a = 0 if n != 5 else S[[s[0] for s in S].index(5)][3]; best = (0, 0)
        for s in range(a, N-20000, 40000):     # candidate lines from pieces of 20,000
            z = u[s:s+20000]; z = z-z.mean(); g = oaconvolve(x.astype("f4")-x.mean(), z[::-1].astype("f4"), "valid"); l = int(g.argmax())-s
            i, j = max(a, -l), min(N, len(x)-l); v = np.mean(lk(u[i:j], x[i+l:j+l], 4096) >= .9) if j-i > 300000 else 0
            if v > best[0]: best = (v, l)
        print("/".join(f.split("/")[-5:]), "BRINE", n, f"from {a}: best single line {best[1]}, blocks of 4,096 at 0.9: {best[0]*100:.1f}%", flush=True)
