"""whole.py KEY side t length below-Hz [control] : one sound over the whole of all 23 soundtracks, slowed 1.015 to 9.05 times (and, where the other sound is the faster one, that one slowed: only at the speeds already
found, by follow.py). Every place that meets A and C. Writes whole-KEY-t.tsv."""
from match import *
def places(x, sr, t, d, fA, F, lim, need=.45):
    """All speeds; every speed peak with score >= need, re-tuned, with its 1%-off score."""
    step = .7 / (fA * d); qs = grid(1.015, 9.05, step); T0 = template(x, sr, t, d, fA); res = np.zeros((len(qs), 2))
    for i, q in enumerate(qs):
        if min(fA, lim * q) * d < 120: continue
        res[i] = score_fast(T0, q, fA, F) if fA / q <= lim else score_fast(template(x, sr, t, d, lim * q), q, lim * q, F)
    o = np.nan_to_num(res[:, 0]); full = o.copy(); out = []
    while o.max() >= need * .8 and len(out) < 40:
        i = int(o.argmax()); q, p = qs[i], res[i, 1]; o[abs(np.log(qs / q)) < .006] = 0; p0 = max(0., p - .3); B = cut(F.y, F.T.sr, p0, p + q * d + .3)
        def at(q): return score(T0, q, fA, B) if fA / q <= lim else score(template(x, sr, t, d, lim * q), q, lim * q, B)
        b = (0, 0, q)
        for z in np.linspace(-step, step, 21): r, rt = at(q * np.exp(z)); r = np.nan_to_num(r); j = int(r.argmax()); b = max(b, (float(r[j]), j / rt, q * np.exp(z)))
        s, pp, q = b
        def near(z): r, rt = at(q * z); j = int(pp * rt); w = int(.02 * q * d * rt) + 2; r = np.nan_to_num(r[max(0, j - w):j + w + 1]); return float(r.max()) if len(r) else 0.
        if s >= need: out.append((q, s, p0 + pp, max(near(.99), near(1.01))))
    return out, float(np.median(full[full > 0])) if (full > 0).any() else 0.
if __name__ == "__main__":
    k, c, t, d, fA = sys.argv[1], int(sys.argv[2]), *map(float, sys.argv[3:6]); x = load(k)[:, c]; ctl = len(sys.argv) > 6; out = open(f"{H}/whole-{k}-{t:g}{'-control' if ctl else ''}.tsv", "w")
    S = cut(x, SR[k[:2]], max(0, t - .1), t + d + .1); print("against itself 1%% slower %.2f" % score(template(x, SR[k[:2]], t, d, fA), 1.01, fA, S)[0].max())
    J = [(kk, cc) for kk in files() for cc in (0, 1)] if not ctl else [("others", z) for z in range(4)]
    for kk, cc in J:
        if ctl: y, w = others("BE" if cc < 2 else "BR", 1500 if cc < 2 else 740); s = "BE" if cc < 2 else "BR"; h = len(y) // 2; y = y[(cc % 2) * h:(cc % 2 + 1) * h]
        else: y, s = load(kk)[:, cc], kk[:2]
        F = Lib(y, SR[s], LIM[s]); F.y = y; r, med = places(x, SR[k[:2]], t, d, fA, F, LIM[s])
        good = [z for z in r if z[1] >= .5 and z[3] < z[1] / 2]; print(kk, cc, "typical best at a speed %.2f; %d places over 0.45, %d meet A and C:" % (med, len(r), len(good)), " ".join("%+.2f:%.2f@%.2f" % (12 * np.log2(z[0]), z[1], z[2]) for z in sorted(good, key=lambda z: -z[1])[:14]), flush=True)
        for q, s_, p, off in r: out.write(f"{kk}\t{cc}\t{p:.3f}\t{q:.4f}\t{12*np.log2(q):.2f}\t{s_:.3f}\t{off:.2f}\n")
        out.flush()
