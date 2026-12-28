"""Chooses settings and method for one panel, and reports.   PY -B analysis/undither/choose.py "bottom left" > analysis/undither/scores-bottom-left.txt   (also writes the final estimates to WORK/NAME.npz; WORK is the second argument)"""
import sys, os, json, time; sys.path.insert(0, "analysis/undither")
from engine import *
WIDTHS = (1., 1.4, 2., 2.8, 4., 5.6, 8., 11.); FP = 4 * np.pi
def candidates(C, short=False):
    c = {("plain", w, a): None for w in WIDTHS for a in (.3, 1., 3.)}
    c |= {("adapt", h, l, 1.): None for h in (8., 14., 20.) for l in (12., 24., 48., 96.)}
    c |= {("tv", k, l): None for k in (1, 2) for l in (1.5, 3., 6., 12.)}
    c |= {("patch", p, h, 1.): None for p in (1.4, 2., 2.8, 4., 5.6) for h in (4., 8., 16., 32.)}
    c |= {("vote", r, b, 1.): None for r in (3., 6., 10., 16., 25.) for b in (.1, .3, 1.)}
    if pure(C): c |= {("plain, formula", w, e): None for w in WIDTHS for e in (.05, .2, .5)}; c |= {("tv, formula", l): None for l in (3., 6., 12.)}
    return [k for k in c if not short or k[0] in ("plain", "patch", "vote")]
pure = lambda C: len(C) == 8 and set(np.unique(C)) <= {0, 255}
def fits(z, C, want, base=None):
    "yields (setting, chances) for every setting asked for; groups what can share work"
    K = len(C); Y, M = onehot(z, K); cv = Conv(Y, M); m = mean(z, K); o = {}; g = {}
    pl = lambda w, a=1.: ratio(o[w] if w in o else o.setdefault(w, cv(kernel(w))), m, a)
    for s in want:
        if s[0] == "plain": yield s, pl(s[1], s[2])
        elif s[0] == "plain, formula": yield s, formula(pl(s[1]), C, s[2])
        elif s[0] == "adapt": yield s, adapt(z, K, *s[1:])
        elif s[0] == "tv": yield s, tv(z, K, s[2], s[1], pl(4.))
        elif s[0] == "tv, formula": yield s, tvc(z, C, s[1], pl(4.))
        elif s[0] == "patch": g.setdefault(s[1], []).append(s[2])
    for p, hs in g.items():
        for h, q in zip(hs, patch(z, K, pl(p), FP * p * p, hs, 1.)): yield ("patch", p, h, 1.), q
    v = [s for s in want if s[0] == "vote"]
    if v:
        for s, q in zip(v, vote(z, K, 1., [s[1:3] for s in v])): yield s, q
def held(y, s): z = y.copy(); o = leave(y, s); z[o] = -1; return z, o
def weights(P):
    "mixture weights with the highest likelihood; P: methods x places, chance given to what was there"
    w = np.ones(len(P)) / len(P)
    for _ in range(300): r = w[:, None] * P; w = (r / r.sum(0)).mean(1)
    return w
def study(y, C, sets=8, choose=3, say=print, short=False):
    ch, idx = blocks(*y.shape); S = {}; t = time.time(); cand = candidates(C, short)
    for s in range(choose):
        z, o = held(y, s)
        for k, q in fits(z, C, cand): S.setdefault(k, []).append(ll(q, y, o & ch).mean() * 1000)
    S = {k: np.mean(v) for k, v in S.items()}; best = {}
    for k in S:
        if k[0] not in best or S[k] > S[best[k[0]]]: best[k[0]] = k
    say("choosing blocks, leave-out sets 1 to %d: score of the best setting of each kind (%.0f s)" % (choose, time.time() - t))
    for k in best.values(): say("    %-34s %9.3f" % (" ".join(map(str, k)), S[k]))
    say("    plain by width: " + "  ".join("%g: %.2f" % (w, max(S[("plain", w, a)] for a in (.3, 1., 3.))) for w in WIDTHS))
    base = max((best[k] for k in best if k.startswith("plain")), key=S.get); kinds = [best[k] for k in best]
    # mix, on the choosing blocks
    pr = {k: [] for k in kinds}; rep = {}; nb_ = idx.max() + 1; cnt = np.zeros((sets, nb_)); extra = [("plain", w, base[2] if base[0] == "plain" else 1.) for w in WIDTHS]; want = list(dict.fromkeys(kinds + extra)); keep = []
    for s in range(sets):
        z, o = held(y, s); D = {k: q for k, q in fits(z, C, want)}; 
        if s < choose:
            for k in kinds: pr[k].append(np.exp(ll(D[k], y, o & ch)))
        i, j = np.nonzero(o & ~ch); keep.append((idx[i, j], {k: np.exp(np.log(D[k][y[i, j], i, j])) for k in want}))
    w = weights(np.stack([np.concatenate(pr[k]) for k in kinds])); w[w < .02] = 0; w /= w.sum(); mix = np.mean([np.log(sum(a * p for a, p in zip(w, x))).mean() * 1000 for x in zip(*[pr[k] for k in kinds])])
    say("    %-34s %9.3f   weights %s" % ("mix", mix, ", ".join("%s %.2f" % (k[0], a) for k, a in zip(kinds, w) if a > 0)))
    for s, (b, d) in enumerate(keep):
        cnt[s] = np.bincount(b, minlength=nb_); d["mix"] = sum(a * d[k] for a, k in zip(w, kinds))
        for k in d: rep.setdefault(k, np.zeros((sets, nb_)))[s] = np.bincount(b, np.log(d[k]), minlength=nb_) * 1000
    use = np.flatnonzero(cnt.sum(0)); g = np.random.default_rng(3); draw = g.choice(use, (1000, len(use)))
    say("baseline: " + " ".join(map(str, base))); say("REPORT BLOCKS, %d leave-out sets, %d places in all, %d blocks" % (sets, cnt.sum(), len(use))); say("    %-34s %9s %8s %8s %18s %8s  M1" % ("method", "score", "gain", "spread", "95% range", "better in")); out = {}
    hind = max(extra, key=lambda k: rep[k].sum()); order = kinds + ["mix"] + ([hind] if hind not in kinds else [])
    for k in order:
        r = rep[k]; d = r - rep[base]; per = d.sum(1) / cnt.sum(1); n = cnt[:, draw].sum((0, 2)); bt = d[:, draw].sum((0, 2)) / n; lo, hi = np.percentile(bt, [2.5, 97.5]); sd = per.std(ddof=1); ok = k != base and per.mean() > sd and lo > 0
        nm = k if k == "mix" else " ".join(map(str, k)); out[nm] = (r.sum() / cnt.sum(), per.mean(), sd, lo, hi, bool(ok)); say("    %-34s %9.3f %8.3f %8.3f %8.3f to %6.3f %5d of %d  %s" % (nm + (" (hindsight)" if k == hind and k not in kinds else ""), r.sum() / cnt.sum(), per.mean(), sd, lo, hi, (per > 0).sum(), sets, "-" if k == base else "yes" if ok else "no"))
    h = rep[hind]; m = rep["mix"]; say("    mix against the best width in hindsight (%g): %.3f" % (hind[1], (m - h).sum() / cnt.sum()))
    # the picture: best kind on the choosing blocks, if it passes on the report blocks
    top = max(kinds + ["mix"], key=lambda k: mix if k == "mix" else S[k]); nm = top if top == "mix" else " ".join(map(str, top)); passed = out[nm][5]; say("chosen on the choosing blocks: %s; M1 %s" % (nm, "PASSED" if passed else "NOT PASSED: no better than a plain average"))
    return dict(base=base, kinds=kinds, w=w.tolist(), chosen=top if passed else base, passed=passed)
def build(y, C, r, which):
    "the estimate from all dots. which: 'chosen' or 'base'"
    k = r[which] if which == "chosen" else r["base"]; k = tuple(k) if not isinstance(k, str) else k
    if k != "mix": return next(q for _, q in fits(y, C, [k]))
    D = dict(fits(y, C, [tuple(t) for t, a in zip(r["kinds"], r["w"]) if a > 0])); return sum(a * D[tuple(t)] for t, a in zip(r["kinds"], r["w"]) if a > 0)
if __name__ == "__main__":
    import panels
    n, W = sys.argv[1:3]; p = panels.everything()[n]; y, C = p["y"], p["C"]; print(n, y.shape, "classes:", "  ".join(",".join(map(str, c)) for c in C)); r = study(y, C, say=lambda s: print(s, flush=True), short=n[0] in "HJ")
    f = n.replace(",", "").replace(" ", "-"); json.dump(r, open(f"analysis/undither/settings-{f}.json", "w")); np.savez_compressed(f"{W}/{f}.npz", q=build(y, C, r, "chosen").astype(np.float16), base=build(y, C, r, "base").astype(np.float16), y=y, C=C)
