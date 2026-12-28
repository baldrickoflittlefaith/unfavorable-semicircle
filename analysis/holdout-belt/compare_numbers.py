"""compare_numbers.py GROUPS.pkl STRANDS.pkl POINTS.tsv OUT.pkl : steps 4 and 5. Differences of entry numbers along overlays; high bytes after the leak is taken off. Numbers only."""
import sys, pickle, warnings, numpy as np
from overlay import streams, sounds
from entry_numbers import find, KN
warnings.simplefilter("ignore"); TR = np.r_[[np.nan]*2, 0, 0, np.nan, 0, 0, 0, KN[8:]-1]+1       # true bytes + 1; unknown: low, high, flag
def frames(o, lim=.93):
    "frames with the leak taken off: rows of (place, low, high, 3rd, 4th, flag), and the leak"
    F = find(o, lim)
    if len(F) < 5: return np.array([[f[0], *f[4:]] for f in F]).reshape(-1, 6), None
    X, Y, W = [], [], []; Z = []
    for f in F:
        z = f[3]+f[2]*o[f[0]:f[0]+36]; Z.append(z); v = np.where(np.isfinite(TR), TR, z); v[1] = 1; v[4] = 4
        for i in range(8, 36-3):
            X.append([v[i+k] for k in (-3, -2, -1, 1, 2, 3)]+[v[i], 1]); Y.append(z[i])
    k = np.linalg.lstsq(np.array(X), np.array(Y), rcond=None)[0]; Q = []
    for f, z in zip(F, Z):
        lo, hi, fl = z[0], z[1], z[4]
        for _ in range(4):
            v = np.r_[lo, hi, 1, 1, fl, TR[5:]]; g = lambda i: (z[i]-k[-1]-sum(c*v[i+s] for c, s in zip(k, (-3, -2, -1, 1, 2, 3)) if 0 <= i+s))/k[6]; lo, hi, fl = g(0), g(1), g(4)
        Q.append([f[0], lo-1, hi-1, g(2)-1, g(3)-1, fl-1])
    return np.array(Q), k
if __name__ == "__main__":
    L = sounds(*sys.argv[1:3]); P = np.array([float(l.split("\t")[1]) for l in open(sys.argv[3]) if l[0].isdigit()]); S = streams(P); mod = lambda x: (np.asarray(x)+128) % 256-128; sm = lambda x: "%5.1f+-%.1f" % (np.mean(x), np.std(x)/np.sqrt(len(x)))
    H = {n: frames(h, .9)[0] for n, h in S.items()}; G = {k: frames(o)[0] for k, (t, o) in L.items()}
    for n, q in H.items():
        t = q[:, 0]; best = min(((np.median(abs(mod(q[:, 1]-a-b*t))), a, b) for a in range(256) for b in np.arange(.012, .034, .0005))); g = abs(mod(q[:, 1]-best[1]-best[2]*t)) < 25; a, b = best[1:]; print("HOLDOUT", n, len(q), "frames; numbers climb from %.0f at its first byte by %.4f a byte, middle miss %.1f, within 25: %d; at its last frame %.0f | high" % (a, b, best[0], g.sum(), a+b*t[-1]), sm(q[g, 2]), "3rd", sm(q[g, 3]), "4th", sm(q[g, 4]), "flag", sm(q[g, 5]))
    print("\nstep 4: overlays with 3 frames or more in common"); D = []; seen = set()
    for n, q in H.items():
        h = S[n]
        for k, r in G.items():
            if not len(r): continue
            d = np.unique((r[:, None, 0]-q[None, :, 0]).astype(int))
            for x in d:
                j = [(a, b) for a in range(len(q)) for b in range(len(r)) if r[b, 0]-q[a, 0] == x]
                if len(j) < 3: continue
                e = mod(np.array([q[a, 1]-r[b, 1] for a, b in j])); c = np.angle(np.mean(np.exp(2j*np.pi*e/256)))*128/np.pi; o = L[k][1]; z = []
                for i in range(max(0, -x), min(len(h), len(o)-x)-59, 60):
                    u, v = h[i:i+60], o[i+x:i+x+60]; f = np.isfinite(u) & np.isfinite(v); z.append(np.corrcoef(u[f], v[f])[0, 1] if f.sum() >= 40 else np.nan)
                z = np.array(z); z = z[np.isfinite(z)]; D.append((n, k, int(x), len(j), float(c), float(np.median(abs(mod(e-c)))), float((z >= .7).mean()) if len(z) else 0, len(z)))
    for pre, w in (("A", "single sounds"), ("S", "strands")):
        d = [x for x in D if x[1][0] == pre]; c = np.array([x[4] for x in d]); a = np.array([x[6] for x in d]); print(w, len(d), "overlays; |difference| under 8:", int((abs(c) < 8).sum()), "(by luck %.1f)" % (len(d)/16), "| all rows at 0.7:", int((a == 1).sum()), "| both (SAME PLACE):", int(((a == 1) & (abs(c) < 8)).sum())); print("   differences, counts in 16 parts of 256:", np.histogram(c, np.arange(-128, 129, 16))[0])
        for x in sorted(d, key=lambda x: (-x[6]*np.sqrt(x[7])))[:14]: print("   %s on %-4s distance %5d, %2d frames, difference %4.0f (+-%.0f), rows at 0.7: %3.0f %% of %d" % (*x[:6], 100*x[6], x[7]))
    print("\nstep 5: strands with 10 frames or more")
    for k, r in G.items():
        if k[0] == "S" and len(r) >= 10: print("  %-4s %3d frames over %5d bytes | low" % (k, len(r), np.ptp(r[:, 0])), " ".join("%.0f" % (v % 256) for v in r[:: max(1, len(r)//10), 1]), "| high", sm(r[:, 2]), "3rd", sm(r[:, 3]), "4th", sm(r[:, 4]), "flag", sm(r[:, 5]))
    pickle.dump((H, G, D), open(sys.argv[4], "wb"))
