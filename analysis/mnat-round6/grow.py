"""grow.py GROUPS STRANDS FRAMES AUDIO PUB OUT [strands] : step 1c. More known values, solved again; the error of names left out"""
from solve import *; from names import *
def strings(z, sg):
    """places a, b of runs that are not byte 0 (z: bytes, one a place)"""
    o = z > max(9., 4 * sg) if sg < 4 else z > 14; e = np.flatnonzero(np.diff(np.r_[False, o, False].astype(int))); return list(zip(e[::2].tolist(), e[1::2].tolist()))
def more(P, x, sg, D, shut):
    """places (of the moving kind) that can be taken as known; shut: places never touched"""
    z = x[P["par"]::2] - 1; k = np.zeros(len(z), bool); v = np.zeros(len(z)); low = np.abs(z) < 2 * sg; e = np.flatnonzero(np.diff(np.r_[False, low, False].astype(int)))
    for a, b in zip(e[::2], e[1::2]):
        if b - a >= 3: k[a:b] = True
    got = []
    for a, b in strings(z, sg):
        if b - a >= 8:
            r = name(z[a:b], D, min(3., 1.3 * sg))
            if r: k[a:b] = True; v[a:b] = list(r[0]); got.append((a, b, r))
    k[shut] = False; return k, v + 1, [g for g in got if not shut[g[0]:g[1]].any()]
def run(P, AU, D, F=5, rounds=2, sg0=None, keepall=False, **kw):
    s, h, known, e0 = start(P, AU); keep = s.r, s.t0; nm = P["names"]; out = {}; X = []
    for c in range(F + 1):
        if c == F and not keepall: break
        s.r, s.t0 = keep; x, kn = put(P, h, known, lambda j: c == F or j % F != c); x, H, V, _, _ = loop(s, x, kn, **kw); shut = np.zeros(len(x[P["par"]::2]), bool); errs = []
        for j, (u, t) in enumerate(nm):
            if c < F and j % F == c: shut[(u - P["par"]) // 2:(u - P["par"]) // 2 + len(t)] = True
        for g in range(rounds + 1):
            if c < F: out.setdefault(g, []).extend((j, u, t, x[u:u + 2 * len(t):2] - np.array([q + 1 for q in t])) for j, (u, t) in enumerate(nm) if j % F == c)
            if g == rounds: break
            sg = float(np.sqrt(np.mean(np.concatenate([q[3] for q in out[g]]) ** 2))) if out.get(g) else 3.
            if not sg0 is None: sg = sg0
            if sg > 6: continue
            k, v, got = more(P, x, sg, D, shut); y = x.copy(); kk = known.copy(); i = np.flatnonzero(k) * 2 + P["par"]; y[i] = v[k]; kk[i] = True; y2, kn2 = put(P, y, known, lambda j: c == F or j % F != c); y2[i] = np.where(kn[i], y2[i], v[k]); y2[known] = 0; x, H, V, _, _ = loop(s, y2, kn2 | kk, **kw)
        if c == F: out["x"] = x; out["known"] = kn2 | kk if sg <= 6 else kn; out["s"] = (s.r, s.t0); out["H"] = H; out["got"] = got if sg <= 6 else []
    return out
stat = lambda E: (float(np.median(np.abs(np.concatenate([q[3] for q in E])))), float(np.sqrt(np.mean(np.concatenate([q[3] for q in E]) ** 2))))
if __name__ == "__main__":
    q, N, D = load(sys.argv[5]); PL = playings(*sys.argv[1:4]); W = [int(a) for a in sys.argv[7].split(",")] if len(sys.argv) > 7 else None; res = []
    for P in PL:
        nl = sum(len(t) for _, t in P["names"])
        if (W and P["strand"] not in W) or nl < 60 or len(P["names"]) < 5: continue
        try: o = run(P, sys.argv[4], D, keepall=True)
        except np.linalg.LinAlgError: print("strand", P["strand"], "not solved"); continue
        R = P["rec"]; st = [stat(o[g]) for g in (0, 1, 2)]; res.append(dict(strand=P["strand"], i=P["i"], off=P["off"], par=P["par"], K=P["K"], names=P["names"], stat=st, **{str(k): v for k, v in o.items()}))
        print("strand %2d %-4s %s %6.2f s: %3d names %4d letters | median / RMS left out: first %.2f / %.2f, more known %.2f / %.2f, %.2f / %.2f | known places %d of %d, further public strings %d" % (P["strand"], R["track"], R["side"], R["start"], len(P["names"]), nl, *st[0], *st[1], *st[2], o["known"][P["par"]::2].sum(), P["K"] // 2, len(o["got"])), flush=True)
    pickle.dump(res, open(sys.argv[6], "wb")); a = np.array([r["stat"] for r in res]); print("mean of logs: median", np.round(np.exp(np.log(a[:, :, 0]).mean(0)), 2), "RMS", np.round(np.exp(np.log(a[:, :, 1]).mean(0)), 2))
