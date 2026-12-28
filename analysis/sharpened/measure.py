"""A and D: statistics, groups excluded and fitting.   nice PY -B analysis/sharpened/measure.py FOLDERS_WITH_PHOTOGRAPHS > analysis/sharpened/measure.txt
The method is tested on the test pictures for every size and loss first; the real picture is scored after that."""
from lib import *
def load():
    P = processes(); T = []; ph = photos(sys.argv[1:])
    for (n, s), a in ph.items():
        for g, L in P.items():
            for t, f in L: T.append((n, s, g, t, video(f(a)).astype(np.uint8)))
    D = []
    for (n, s), a in ph.items():
        z = times(a, I3 + o8, 6); im = Image.fromarray(z.astype(np.uint8)); big = np.asarray(im.resize((int(im.width * 1.1), int(im.height * 1.1)), Image.BILINEAR)).astype(float)
        for t, b in (("then JPEG 75", jpeg(z, 75)), ("then enlarged 1.1", big), ("then blur 0.7", q8(each(z, lambda c: gf(c, .7))))): D.append((n, s, "later", t, video(b).astype(np.uint8)))
    return T, D
def feats(T, m):
    F = []
    for *_, a in T:
        h, w = min(a.shape[0], m.shape[0]), min(a.shape[1], m.shape[1]); y, x = (a.shape[0] - h) // 2, (a.shape[1] - w) // 2; F.append(stats(a[y:y + h, x:x + w], m[:h, :w]))
    return np.array([f if f is not None else np.full(16, np.nan) for f in F])
class Judge:
    def __init__(s, T, F):
        s.src = np.array([t[0] for t in T]); s.g = np.array([t[2] for t in T]); s.G = list(dict.fromkeys(s.g)); s.use = np.isfinite(F).mean(0) > .8; s.md = np.nanmedian(F, 0); s.sd = np.nanstd(F, 0) + 1e-6; s.X = s.scale(F); s.own = {}
        E = np.abs(s.X[:, None] - s.X[None]); s.E = np.sqrt((E ** 2).sum(-1)); s.ref = {g: np.array([s.dist(s.E[i], g, s.src[i]) for i in np.flatnonzero(s.g == g)]) for g in s.G}
    def scale(s, F): return np.where(np.isfinite(F), (F - s.md) / s.sd, 0)[..., s.use]
    def dist(s, e, g, leave=None): k = s.g == g; k = k & (s.src != leave) if leave else k; return np.sort(e[k])[:3].mean()
    def score(s, e, leave=None):
        d = {g: s.dist(e, g, leave) for g in s.G}; return d, {g: (s.ref[g] >= d[g]).mean() for g in s.G}
    def new(s, f): return np.sqrt(((s.scale(f) - s.X) ** 2).sum(-1))
if __name__ == "__main__":
    T, D = load(); R = real(); print("test pictures", len(T), "| statistics:", ", ".join(NAMESF)); cache = {}; first = True
    for name, (a, m) in R.items():
        h, w = min(300, m.shape[0]), min(300, m.shape[1]); m0 = m[:h, :w]; key = (h, w, m0.tobytes() if m0.mean() < .995 else 1)
        if key not in cache:
            F = feats(T, m0 if m0.mean() < .995 else np.ones((h, w), bool)); J = Judge(T, F); r = {"a": [], "b": [], "c": []}; fam = {}
            for i in range(len(T)):
                d, p = J.score(J.E[i], J.src[i]); g = J.g[i]; near = FAMILY(min(d, key=d.get)) == FAMILY(g); r["c"].append(near); fam.setdefault(g, []).append((near, p[g] >= .03, p["untouched"] < .03, p["9/-1 4-10"] < .03))
                if g == "9/-1 4-10": r["a"].append(p["untouched"] < .03)
                if g == "untouched": r["b"].append(p["9/-1 4-10"] < .03)
            cache[key] = (J, {k: np.mean(v) for k, v in r.items()}, fam)
        J, r, fam = cache[key]; good = r["a"] >= .9 and r["b"] >= .9 and r["c"] >= .8
        if first:
            first = False; print("METHOD, size of", name, "| group | right family nearest | own group kept | untouched excluded | 9/-1 4-10 excluded")
            for g, v in fam.items(): print("  ", g, "|", " | ".join("%.2f" % x for x in np.mean(v, 0)))
            FD = feats(D, m0)
            for t in dict.fromkeys(d[3] for d in D):
                S = [J.score(J.new(FD[i]), d[0])[1] for i, d in enumerate(D) if d[3] == t]; print("   D. 9/-1 x6", t, "| some sharpening group fits (0.10) %.2f | untouched excluded %.2f | 9/-1 4-10 excluded %.2f" % (np.mean([max(p[g] for g in p if g[0] in "95") >= .1 for p in S]), np.mean([p["untouched"] < .03 for p in S]), np.mean([p["9/-1 4-10"] < .03 for p in S])))
        f = stats(a, m); d, p = J.score(J.new(f)); fits = [g for g in p if p[g] >= .1]; ex = [g for g in p if p[g] < .03]; near = min(d, key=d.get)
        lik = any(g[0] in "95" for g in fits) and all(p[g] < .03 for g in ("untouched", "noise", "posterised", "dithered", "edges"))
        print(f"{name} | {a.shape[1]} x {a.shape[0]}, shown {m.mean():.2f} | method a {r['a']:.2f} b {r['b']:.2f} c {r['c']:.2f} {'ok' if good else 'MISSED'} | nearest {near} ({d[near]:.2f}; own spread {np.quantile(J.ref[near], .97):.2f}) | fits: {', '.join(f'{g} {p[g]:.2f}' for g in fits) or 'none'} | open: {', '.join(f'{g} {p[g]:.2f}' for g in p if .03 <= p[g] < .1) or '-'} | {'LIKELY SHARPENED' if lik else 'not shown'} | {np.round(f, 2).tolist()}", flush=True)
