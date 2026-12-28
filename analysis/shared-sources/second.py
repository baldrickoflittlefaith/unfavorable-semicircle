"""Second test: one half of the overlap finds the place, the other half confirms it. Marks in CHECKS.txt.
nice PY -B analysis/shared-sources/second.py PHOTOFOLDERS... > analysis/shared-sources/second.txt   Reads search_a.tsv and search_b.tsv; writes second.tsv"""
import sys, os; sys.path.insert(0, "analysis/shared-sources")
from lib import *
from search_a import items
SIDE, TOP = 128, 220
KNOWN = [{"LOCK", "RELOCK"}, {"BRILL", "BRILL 49999", "BRINE", "NIL"}, {"HARVEST", "DEPTH"}]
I = items(); IX = {(i[0], i[1]): n for n, i in enumerate(I)}; vid = {i[0]: i[2] for i in I}
def known(a, b): return any({vid[a], vid[b]} <= k for k in KNOWN)
def rows(f): return list(csv.DictReader(open(H + f), delimiter="\t"))
def pic(k, tag, shuf):
    k, tag, v, kind, a, s = I[IX[k, tag]]; a = a.to(dev)
    if shuf: a = resize(a, a.shape[1] * s[0], a.shape[2] * s[1]); return shuffled(work(a.cpu(), (1, 1), 64, 110), IX[k, tag])   # the very picture of the search
    return resize(a, a.shape[1] * s[0], a.shape[2] * s[1]) if s != (1, 1) else a
def fit(half, B, places=None, need=.8):
    "likeness of the half at every place of B (one view); 0 where less than need of it is covered"
    (t, mt), (b, mb) = half, B; h, w = t.shape; H2, W2 = b.shape; n = (H2 + h, W2 + w); F = lambda a: torch.fft.rfft2(a, n); X = lambda a, c: torch.fft.irfft2(a.conj() * c, n); fb, fb2, fm = F(b), F(b * b), F(mb)
    ft, fm2 = F(t), F(mt); cov = X(fm2, fm); e1 = X(F(t * t), fm); e2 = X(fm2, fb2); ok = (cov >= need * mt.sum()) & (e1 > .3 * (t * t).sum()) & (e2 > .1 * (b * b).sum() / mb.sum() * cov); return torch.where(ok, X(ft, fb) / (e1 * e2).clamp_min(1e-6).sqrt(), 0.), ok
def test(r, which):
    "r: a line of a search. Gives, for each cut and each finding half: likeness found, likeness confirmed, share of places as good, places"
    c = VIEW.index(r["view"]); u = TURN.index(r["turn"]); B = pic(r["upon"], r["shape2"], r["kind"] == "shuffled"); A = pic(r["laid"], r["shape"], False)
    if which == "A": h, w = A.shape[1:]; y, x, p, q = dict(windows(A))[r["window"]]; A = A[:, y:y + p, x:x + q]
    A = turn(A, u); bh0, bw0 = int(r["upon_height"]), int(r["upon_width"]); ha, wa, y0, x0 = (int(r[k]) for k in ("height", "width", "row", "column")); f = min(SIDE / math.sqrt(bh0 * bw0), TOP / max(bh0, bw0), max(1., B.shape[1] / bh0)); BB = resize(B, round(bh0 * f), round(bw0 * f)); b, mb = views(BB); b = b[c]; bh, bw = mb.shape; out = []
    ya, yb, xa, xb = max(0, -y0) / ha, min(ha, bh0 - y0) / ha, max(0, -x0) / wa, min(wa, bw0 - x0) / wa     # the overlap, as shares of the laid piece
    for cut in ("left/right", "top/bottom"):
        ym, xm = (ya + yb) / 2, (xa + xb) / 2; S = [(ya, yb, xa, xm), (ya, yb, xm, xb)] if cut == "left/right" else [(ya, ym, xa, xb), (ym, yb, xa, xb)]
        for finder in (0, 1):
            best = None
            for dr in (.94, .96, .98, 1, 1.02, 1.04, 1.06):
                for dz in (.94, .97, 1, 1.03, 1.06):
                    h, w = round(ha * f * dr * dz ** .5), round(wa * f * dr / dz ** .5); T = resize(A, max(6, h), max(6, w)); h, w = T.shape[1:]; piece = lambda s: T[:, round(s[0] * h):round(s[1] * h), round(s[2] * w):round(s[3] * w)]; q = piece(S[finder])
                    if min(q.shape[1:]) < 5: continue
                    v, m = views(q); r1, _ = fit((v[c], m), (b, mb), need=.6); cy, cx = (y0 * f + ha * f / 2 - h / 2 + round(S[finder][0] * h)), (x0 * f + wa * f / 2 - w / 2 + round(S[finder][2] * w)); ys = (torch.arange(-6, 7, device=dev) + round(cy)) % r1.shape[0]; xs = (torch.arange(-6, 7, device=dev) + round(cx)) % r1.shape[1]
                    z = r1[ys][:, xs]; i = int(z.abs().argmax()); g = float(z.flatten()[i])
                    if best is None or abs(g) > abs(best[0]): best = (g, dr, dz, round(cy) + i // 13 - 6 - round(S[finder][0] * h), round(cx) + i % 13 - 6 - round(S[finder][2] * w), T)
            if best is None: continue
            g, dr, dz, Y, X, T = best; h, w = T.shape[1:]; s = S[1 - finder]; q = T[:, round(s[0] * h):round(s[1] * h), round(s[2] * w):round(s[3] * w)]
            if min(q.shape[1:]) < 5: continue
            v, m = views(q); r2, ok = fit((v[c], m), (b, mb), need=.8); r2 = r2 * (1 if g > 0 else -1); n0, n1 = r2.shape; py, px = Y + round(s[0] * h), X + round(s[2] * w); ys = (torch.arange(-2, 3, device=dev) + py) % n0; xs = (torch.arange(-2, 3, device=dev) + px) % n1; got = float(r2[ys][:, xs].max()); near = torch.zeros_like(ok); near[ys[:, None], xs[None]] = True
            N = int(ok.sum()); good = int((r2[ok & ~near] >= got).sum()) if got > 0 else N; out.append((cut, finder, round(g, 3), round(got, 3), good / max(1, N), N, dr, dz, Y / f, X / f))
    return out
def verdict(o): return any(all(any(x[0] == cut and x[1] == i and x[4] <= .002 and x[5] >= 100 for x in o) for i in (0, 1)) for cut in ("left/right", "top/bottom"))
if __name__ == "__main__":
    out = open(H + "second.tsv", "w"); print("search rank group score passed laid shape window upon shape2 view turn ratio squeeze row column height width halves".replace(" ", "\t"), file=out)
    for which, name in (("A", "search_a.tsv"), ("B", "search_b.tsv")):
        L = rows(name); P = {}
        for r in L: P.setdefault((tuple(sorted((r["laid"], r["upon"]))), r["kind"]), []).append(r)
        for v in P.values(): v.sort(key=lambda r: -float(r["score"]))
        best = lambda kinds, kn: sorted([p for p in P.items() if p[0][1] in kinds and (kn is None or known(*p[0][0]) == kn)], key=lambda p: -float(p[1][0]["score"]))
        ctl = best(("control", "shuffled"), None); bar = float(ctl[0][1][0]["score"]); K = best(("real",), True); R = best(("real",), False); above = sum(float(p[1][0]["score"]) > bar for p in R)
        print(f"search {which}: real pairs {len(R)} and {len(K)} known; control pairs {len(ctl)}, best control {bar:.2f} ({ctl[0][0]}); real pairs above it: {above}; middle score real {np.median([float(p[1][0]['score']) for p in R]):.2f}, control {np.median([float(p[1][0]['score']) for p in ctl]):.2f}", flush=True)
        for group, G in (("known", K), ("real", R[:max(30, above)]), ("control", ctl[:30])):
            n = 0
            for rank, ((pr, kind), v) in enumerate(G, 1):
                res = [(r, test(r, which)) for r in v[:3]]; ok = [verdict(o) for _, o in res]; n += any(ok); r, o = res[ok.index(True) if any(ok) else 0]
                print(which, rank, group, r["score"], "PASS" if any(ok) else "no", r["laid"], r["shape"], r.get("window", "whole"), r["upon"], r["shape2"], r["view"], r["turn"], r["ratio"], r.get("squeeze", 1), r["row"], r["column"], r["height"], r["width"], "; ".join(f"{a} {'first' if b == 0 else 'second'} finds {c:.2f}, other {d:.2f}, {e:.2%} of {f_} as good" for a, b, c, d, e, f_, *_ in o), sep="\t", file=out); out.flush()
            print(f"   {group}: {n} of {len(G)} pass the second test", flush=True)
