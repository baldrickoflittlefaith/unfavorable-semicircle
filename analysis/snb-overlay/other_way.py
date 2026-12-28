"""other_way.py real|back|other : search B. The first 0.15 s of one example of every group of equal sounds of the ten soundtracks (or as many pieces of the 20 others), over all references, at every speed. Hits are written as in search.py: reference, start in it, speed, length, soundtrack, time, likeness."""
import sys, collections
from known import *
from plain import of
def examples():
    g = {}; tm = collections.Counter(); short = 0
    for l in open(f"{H}/../sn-samples/sounds-BR.tsv"):
        k, c, a, d, q, _ = l.rstrip("\n").split("\t"); a, d = float(a), float(d)
        if k == "BR16": continue
        if q == "short": short += d; continue
        tm[q] += d
        if q not in g or d > g[q][3]: g[q] = (k, c, a, d)
    return g, tm, short
g, tm, short = examples(); E = [(k+c, a, d) for k, c, a, d in g.values() if d >= .088]; TEN = [f"BR{n}{c}" for n in (0, 1, 12, 13, 15, 18, 19, 32, 45, 48) for c in "LR"]; OTH = [f"OT{i:02d}" for i in range(20)]
def pieces(w):
    if w[:2] == "PL": return [(p["track"], p["t"]+.002, next(L for L in LENS if p["d"]-.004 >= L)) for p in pickle.load(open(f"{W}/plan.pkl", "rb"))]
    if w != "other": return [(TEN.index(k), a+.004, next(L for L in LENS if d-.007 >= L)) for k, a, d in E]
    rng = np.random.default_rng(4); return [(int(rng.integers(20)), float(rng.uniform(0, 169)), next(L for L in LENS if d-.007 >= L)) for k, a, d in E]
class Lib:
    "the references, read at the speed sp, equalised, laid end to end"
    def __init__(s): s.R = Refs(X); s.n = s.R.n.cpu().numpy()
    def at(s, sp, top, fs, L):
        out, own = [], []; st = NF-L+1
        for q in range(0, len(X), 256):
            ii = np.arange(q, min(len(X), q+256)); Y = s.R.wave(torch.tensor(ii, device=D), sp, top); m = (s.n[ii]/SR/sp*fs).astype(int); M = m.max(); pos = torch.arange(M, device=D, dtype=torch.double)/fs*sp*SR*UP; j = pos.long().clamp(max=Y.shape[1]-2); f = (pos-j).float(); Z = Y[:, j]*(1-f)+Y[:, j+1]*f
            keep = torch.arange(M, device=D)[None] < torch.tensor(m, device=D)[:, None]; Z = Z/((Z**2*keep).sum(1, keepdim=True)/keep.sum(1, keepdim=True)+1e-20).sqrt(); out.append(torch.where(keep, Z, 0.)[keep]); own += [(i, k) for i, k in zip(ii, m)]
        y = torch.cat(out); own = np.array(own); lim = np.cumsum(np.r_[0, own[:, 1]]); return y, own[:, 0], lim
if __name__ == "__main__":
    w = sys.argv[1]; cut = .36; names = [f"{w}_{n}" for n in (0, 1, 12, 13, 15, 18, 19, 32, 45, 48)] if w[:2] == "PL" else TEN if w != "other" else OTH; T = Tracks(names, 1200, 2); PC = pieces(w); L_ = Lib(); t9 = time.time(); res = []; used = np.zeros(len(PC), bool); pl = of(names, np.array([p[0] for p in PC]), np.array([p[1] for p in PC]), np.array([p[2] for p in PC])).max(1) if w[:2] != "PL" else np.zeros(len(PC))   # too plain pieces are left out beforehand
    for LL in LENS:
        L = int(LL*T.fs); ii = [i for i, p in enumerate(PC) if p[2] == LL]; C = torch.stack([T.y[PC[i][0]][int(PC[i][1]*T.fs):][:L] for i in ii]); C = C-C.mean(1, keepdim=True); C = C/(C.norm(dim=1, keepdim=True)+1e-20); bw, sh = detail(C, T.fs); ok = ((bw >= 150)&(sh >= .4)).cpu().numpy()&(pl[ii] < .4); C = C[torch.tensor(ok, device=D)]; ii = np.array(ii)[ok]; used[ii] = True; C = C.flip(1) if w == "back" else C; TF = torch.fft.rfft(C, n=NF).conj().resolve_conj().to(torch.chalf); st = NF-L+1
        for sp in speeds(1/8, 4, LL, T.top):
            y, ids, lim = L_.at(sp, T.top, T.fs, L); c = torch.cat([torch.zeros(1, device=D, dtype=torch.double), (y.double()**2).cumsum(0)]); v = c[L:]-c[:-L]; iv = 1/torch.sqrt(v.clamp(min=.05*L)); place = torch.arange(len(iv), device=D); lt = torch.tensor(lim, device=D); o = torch.searchsorted(lt, place, right=True)-1; iv = torch.where(place+L <= lt[o+1], iv.float(), 0.); nb = math.ceil(len(iv)/st); F = (torch.fft.rfft(torch.nn.functional.pad(y, (0, nb*st+NF-len(y))).unfold(0, NF, st)[:nb])/64).to(torch.chalf); IE = torch.zeros(nb*st, device=D); IE[:len(iv)] = iv; IE = IE.reshape(nb, st).half(); B = max(1, 5000//nb); V = []
            for q in range(0, len(TF), B):
                c = torch.fft.irfft(F[None]*TF[q:q+B, None], n=NF)[..., :st].mul_(IE); r = torch.nn.functional.pad(c, (0, -st % 256)).unfold(2, 256, 256); m, j = r.max(-1); h = (m > cut/64).nonzero(); V.append(torch.stack([h[:, 0].double()+q, (h[:, 1]*st+h[:, 2]*256+j[h[:, 0], h[:, 1], h[:, 2]]).double(), m[h[:, 0], h[:, 1], h[:, 2]].double()*64], 1))
            V = torch.cat(V).cpu().numpy()
            if len(V): a = V[:, 1].astype(int); o = np.searchsorted(lim, a, "right")-1; p = ii[V[:, 0].astype(int)]; res.append(np.c_[ids[o], (a-lim[o])/T.fs*sp, np.full(len(V), sp), np.full(len(V), LL), [PC[i][0] for i in p], [PC[i][1] for i in p], V[:, 2]])
    h = np.concatenate(res); n0 = len(h); h = merge(h); R = Refs(X, w == "back"); g_ = h.copy()
    if w == "back": g_[:, 1] = np.maximum(0, L_.n[h[:, 0].astype(int)]/SR-h[:, 1]-h[:, 3]*h[:, 2])
    f = fine(Tracks(names, 2300, 1), R, g_); pickle.dump((h, f, used, PC, names), open(f"{W}/b-{w}.pkl", "wb"))
    print(w, len(PC), "pieces,", int(used.sum()), "with enough detail;", n0, "hits,", len(h), "after merging;", f"{time.time()-t9:.0f} s; pieces with stage 2 over", {c: len(set(map(tuple, h[f[:, 0] >= c][:, 4:6]))) for c in (.4, .45, .5, .55, .6, .7, .8)}, "highest %.3f" % f[:, 0].max(), flush=True)
    if w[:2] == "PL":
        plan = pickle.load(open(f"{W}/plan.pkl", "rb")); got = np.zeros(160); num = {(p[0], p[1]): i for i, p in enumerate(PC)}
        for a in range(len(h)): i = num[int(h[a, 4]), h[a, 5]]; got[i] = max(got[i], f[a, 0]) if h[a, 0] == plan[i]["ref"] and abs(np.log(f[a, 1]/plan[i]["s"])) < .01 else got[i]
        s_ = np.array([p["s"] for p in plan]); print(f"   right reference and speed: over 0.5 {np.mean(got >= .5):.0%} of 160, {np.mean(got[used] >= .5):.0%} of those with enough detail; by speed, of those:", *["%.0f%%" % (100*np.mean(got[used&(s_ >= a)&(s_ < 2*a)] >= .5)) for a in (.125, .25, .5, 1, 2)], "| middle %.2f" % np.median(got[used]), flush=True)
    if w == "real": print(f"groups {len(g)}; time in the ten: groups with an example long enough {sum(tm[q] for q in g if g[q][3] >= .088):.0f} s, short sounds {short:.0f} s")
