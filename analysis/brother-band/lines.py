"""Question 1: every straight line and its exact angle. Angles: 0 = level, 45 = rising to the right, 90 = upright."""
from common import *
def runs(l, step=.25, W=1.5, MIN=20, COV=.85, GAP=2):
    r, c = np.nonzero(l); y = -r.astype(float); x = c.astype(float); cand = []
    for a in np.arange(0, 180, step):
        t = np.deg2rad(a); d = -x * np.sin(t) + y * np.cos(t); m = np.round(x if abs(np.cos(t)) >= abs(np.sin(t)) - 1e-9 else y).astype(int)
        for off in (0, W / 2):
            b = np.floor((d + off) / W).astype(int); o = np.lexsort((m, b)); B, M = b[o], m[o]
            br = np.nonzero((np.diff(B) != 0) | (np.diff(M) > GAP + 1))[0] + 1; s = np.r_[0, br]; e = np.r_[br, len(o)]
            L = M[e - 1] - M[s] + 1; ok = L >= MIN
            new = np.r_[True, (np.diff(M) != 0) | (np.diff(B) != 0)]; cs = np.r_[0, np.cumsum(new)]
            n = cs[e] - cs[s]; ok &= n >= COV * L
            for i in np.nonzero(ok)[0]: cand.append((n[i] - .3 * (e[i] - s[i] - n[i]) + 1e-3 * n[i] / L[i], a, o[s[i]:e[i]], L[i]))
    cand.sort(key=lambda q: -q[0]); used = np.zeros(len(r), bool); out = []
    for sc, a, idx, L in cand:
        if (~used[idx]).mean() < .7: continue
        used[idx] = True; X = np.c_[x[idx], y[idx]]; mu = X.mean(0); w, v = np.linalg.eigh(np.cov((X - mu).T)); th = np.rad2deg(np.arctan2(v[1, 1], v[0, 1])) % 180
        ln = np.sqrt(12 * w[1]); se = np.rad2deg(max(np.sqrt(max(w[0], 0) / len(idx) / w[1]), .3 / ln)); out.append((th, se, ln, -mu[1], mu[0], len(idx), idx))
    return out, r, c
dev = lambda t, k: (t - k + 90) % 180 - 90
if __name__ == "__main__":
    rng = np.random.default_rng(1); good = []; f = open(OUT + "lines.txt", "w")
    def say(*a): print(*a); print(*a, file=f)
    for tr in range(12):
        z = np.zeros((512, 512), bool); T = []
        for i in range(5):
            for j in range(5):
                th = rng.uniform(0, 180); L = rng.uniform(20, 60); s = np.linspace(-L / 2, L / 2, 400); t = np.deg2rad(th)
                z[np.round(50 + 100 * i + rng.uniform() - s * np.sin(t)).astype(int), np.round(50 + 100 * j + rng.uniform() + s * np.cos(t)).astype(int)] = 1; T.append((50 + 100 * i, 50 + 100 * j, th, L))
        o = runs(z)[0]
        for y, x, th, L in T:
            k = [q for q in o if abs(q[3] - y) < 20 and abs(q[4] - x) < 20]; k = max(k, key=lambda q: q[2]) if k else None
            good.append((L, None if k is None else abs(dev(k[0], th)), None if k is None else k[1]))
    m = [q for q in good if q[1] is not None]; say(f"1a control, {len(good)} drawn lines: found {len(m)}, within 3 uncertainties {sum(q[1] <= 3 * q[2] for q in m)}, median error {np.median([q[1] for q in m]):.2f} degrees")
    o, r, c = runs(lit); q = np.arange(512 * 512).reshape(512, 512); s = lit.copy()
    for i in range(0, 512, 8):
        for j in range(0, 512, 8): s[i:i + 8, j:j + 8] = rng.permutation(s[i:i + 8, j:j + 8].ravel()).reshape(8, 8)
    e = empty(lit); os = runs(s)[0]; es = empty(s); Q = lambda O, E, r_, c_: [k for k in O if np.median(E[r_[k[6]], c_[k[6]]]) <= .25]
    rs, cs = np.nonzero(s); a = Q(o, e, r, c); b = Q(os, es, rs, cs); say(f"1b lines found {len(o)}, in the shuffled picture {len(os)}; on empty ground {len(a)}, shuffled {len(b)}")
    np.savez(sys.argv[2], L=np.array([k[:6] for k in o]), quiet=np.array([np.median(e[r[k[6]], c[k[6]]]) <= .25 for k in o])); L = np.array([k[:6] for k in a])
    say("on empty ground, length by angle, bins of 5 degrees centred on multiples of 5:"); h = np.bincount((np.round(L[:, 0] / 5) % 36).astype(int), L[:, 2], 36); say(" ".join(f"{5 * i}:{v:.0f}" for i, v in enumerate(h)))
    fam = np.array([min((0, 45, 90, 135), key=lambda k: abs(dev(t, k))) for t in L[:, 0]]); d = np.array([dev(t, k) for t, k in zip(L[:, 0], fam)])
    say(f"1d share of length over 3 degrees from 0, 45, 90, 135: {L[abs(d) > 3, 2].sum() / L[:, 2].sum():.3f}; if all angles were as likely, 0.867")
    def grp(n, y0, y1, x0, x1):
        k = (L[:, 3] >= y0) & (L[:, 3] < y1) & (L[:, 4] >= x0) & (L[:, 4] < x1)
        for F in (0, 45, 90, 135):
            j = k & (fam == F) & (abs(d) <= 3)
            if j.sum():
                w = 1 / L[j, 1] ** 2; m = (w * d[j]).sum() / w.sum(); chi = (w * (d[j] - m) ** 2).sum(); say(f"  {n}, near {F}: {j.sum()} lines, total length {L[j, 2].sum():.0f}, mean {F + m:.2f} +- {max(1, (chi / max(j.sum() - 1, 1)) ** .5) / w.sum() ** .5:.2f}, exactly on it (within 0.05) {(abs(d[j]) < .05).sum()}, largest departure {abs(d[j]).max():.2f}")
        j = k & (abs(d) > 3); say(f"  {n}, other angles: {j.sum()} lines", " ".join(f"{t:.1f}+-{s:.1f}({l:.0f})" for t, s, l in L[j][np.argsort(-L[j, 2])][:12, :3]))
    grp("whole picture", 0, 512, 0, 512); grp("band", 365, 445, 0, 70); grp("rectangles, lower left", 425, 480, 0, 14); grp("rectangles, lower right", 405, 480, 470, 512); grp("rectangles, middle", 155, 215, 215, 265)
    say("map: longest total direction in squares of 64 (rows down); - none, 0 45 90 135, or x for others")
    for i in range(8):
        row = []
        for j in range(8):
            k = (L[:, 3] // 64 == i) & (L[:, 4] // 64 == j); v = {F: L[k & (fam == F) & (abs(d) <= 3), 2].sum() for F in (0, 45, 90, 135)}; v["x"] = L[k & (abs(d) > 3), 2].sum(); b = max(v, key=v.get); row.append("-" if v[b] == 0 else f"{b}:{v[b]:.0f}/{sum(v.values()):.0f}")
        say("  " + " ".join(f"{x:>12s}" for x in row))
