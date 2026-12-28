"""LOVE: do its pictures come from one source? python -B love.py RAR ; marks: CHECKS.txt, test 4."""
import sys, itertools; from lib import *; from scipy.ndimage import zoom
RAR = sys.argv[1]; PIC = dict(zip("ABCDEFGHI", (20, 45, 58, 65, 70, 100, 180, 330, 436)))
def mid(a, n=32): h = a.shape[0]; o = max(0, (h - n) // 2); return a[o:o + min(n, h), o:o + min(n, h)].astype(float)
L = {c: {k: v.astype(float)[i] for k, i in PIC.items()} for c, v in (("MP4", frames(glob.glob(RAR + "/*LOVE.mp4")[0])), ("WebM", frames(one("LOVE*"))))}
OTH = {}; NO = {}
for n, g in (("HULL", "*HULL*"), ("LANYARD", "*LANYARD*"), ("UPRIGHT", "*UPRIGHT*"), ("DELOCK", "*DELOCK*"), ("CREM", "CREM*"), ("RECOVER", "*RECOVER*"), ("WINGSET", "WINGSET*"), ("RETIO", "RETIO*")):
    V = frames(one(g)); q = np.array([mid(f).std() for f in V]); ok = np.where(q >= 20)[0]; i = ok[np.linspace(0, len(ok) - 1, 9).round().astype(int)]; OTH[n] = [mid(V[k]) for k in i]; NO[n] = i
print("frames of the others:", {k: v.tolist() for k, v in NO.items()})
def treat(a):
    E = [[], []]
    for b in (a, a.T, a[::-1], a.T[::-1]):          # steps downwards: rows i -> i+1 dark to light, all four directions
        s = b[2:-1] - b[1:-2]; m = s > 100; E[0].append((b[0:-3] - b[1:-2])[m]); E[1].append((b[2:-1] - b[3:])[m])
    h = a - gaussian_filter(a, 2); w = lambda k: (co(h[k:], h[:-k]) + co(h[:, k:], h[:, :-k])) / 2; n = [np.roll(a, s, x)[1:-1, 1:-1] for s in (1, -1) for x in (0, 1)]; c = a[1:-1, 1:-1]
    return [np.mean(a <= 8), np.mean(a >= 247), np.mean(np.concatenate(E[0])) if sum(map(len, E[0])) > 4 else 0, np.mean(np.concatenate(E[1])) if sum(map(len, E[1])) > 4 else 0, w(1), w(2), np.mean((c < 128) & (np.min(n, 0) > 160))]
FO = {k: np.array([treat(a) for a in v]) for k, v in OTH.items()}; FL = {c: np.array([treat(a) for a in v.values()]) for c, v in L.items()}; sd = np.concatenate(list(FO.values()) + [FL["MP4"]]).std(0); D = lambda x, y: float(np.sqrt((((x - y) / sd) ** 2).mean()))
print("treatment (black, white, overshoot dark, overshoot light, grain 1, grain 2, single dark dots):"); [print("   LOVE", k, np.round(f, 2).tolist()) for k, f in zip(PIC, FL["MP4"])]; [print("  ", k, np.round(np.median(f, 0), 2).tolist()) for k, f in FO.items()]
same = [D(a, b) for f in FO.values() for a, b in itertools.combinations(f, 2)]; diff = [D(a, b) for p, q in itertools.combinations(FO, 2) for a in FO[p] for b in FO[q]]; same, diff = np.array(same), np.array(diff)
auc = np.mean(same[:, None] < diff[None]); t = max(np.r_[same, diff], key=lambda c: np.mean(same <= c) - np.mean(diff <= c)); print(f"control: same video nearer in {auc:.3f}; best border {t:.2f} (same video under it {np.mean(same <= t):.2f}, two videos {np.mean(diff <= t):.2f})")
for c in L: v = [(D(a, b), x + y) for (x, a), (y, b) in itertools.combinations(zip(PIC, FL[c]), 2)]; print(f"LOVE {c}: {np.mean([d <= t for d, _ in v]):.3f} of 36 pairs under the border, middle {np.median([d for d, _ in v]):.2f}; over it:", [n for d, n in sorted(v, reverse=True) if d > t], "| nearest other video of each picture:", {k: min(((round(float(np.median([D(f, g) for g in FO[o]])), 2), o) for o in FO))for k, f in zip(PIC, FL[c])})


def scene(a, b):
    a, b = [np.kron(q, np.ones((2, 2))) if len(q) == 16 else q for q in (a, b)]; a = gaussian_filter(a, 1.2); best = -1
    for z in (.8, .9, 1, 1.12, 1.25):
        c = gaussian_filter(b, 1.2 * max(1, 1 / z)); m = len(a); g = (np.arange(m) + .5 - m / 2) / z + len(c) / 2 - .5
        for dy in range(-8, 9, 1):
            for dx in range(-8, 9, 1):
                y, x = g + dy, g + dx; vy, vx = (y > -.5) & (y < len(c) - .5), (x > -.5) & (x < len(c) - .5)
                if vy.sum() * vx.sum() < .6 * m * m: continue
                yi, xi = np.clip(np.round(y[vy]).astype(int), 0, len(c) - 1), np.clip(np.round(x[vx]).astype(int), 0, len(c) - 1); p, q = a[np.ix_(vy, vx)].ravel(), c[np.ix_(yi, xi)].ravel(); p, q = p - p.mean(), q - q.mean(); n = np.sqrt((p @ p) * (q @ q))
                if n > 1e-6: best = max(best, float(p @ q / n))
    return best
ways = [lambda a: a, lambda a: np.rot90(a), lambda a: a[:, ::-1], lambda a: a[::-1]]; ch = [scene(a, w(b)) for a in L["MP4"].values() for o in OTH for b in OTH[o][::4] for w in ways[:2]]; lim = np.percentile(ch, 99); print(f"scene: chance from {len(ch)} pairs: middle {np.median(ch):.3f}, 99 of 100 under {lim:.3f}", flush=True)
for o in ("HULL", "LANYARD", "CREM"): q = OTH[o][-4:] if o == "HULL" else OTH[o]; v = [scene(q[i], q[j]) for i, j in itertools.combinations(range(len(q)), 2) if abs(NO[o][i] - NO[o][j]) >= 10]; print(f"control {o}: {np.mean(np.array(v) > lim):.2f} of {len(v)} pairs above it, middle {np.median(v):.3f}", flush=True)
for c in L:
    S = {x + y: scene(L[c][x], L[c][y]) for x, y in itertools.combinations(PIC, 2)}; G = {k: k for k in PIC}
    for k, v in S.items():
        if v > lim: a, b = G[k[0]], G[k[1]]; G = {q: (a if g == b else g) for q, g in G.items()}
    print(f"LOVE {c}:", {k: round(v, 2) for k, v in S.items()}); print("   above chance:", [k for k, v in S.items() if v > lim], "| groups:", ["".join(q for q in PIC if G[q] == g) for g in sorted(set(G.values()))], flush=True)
