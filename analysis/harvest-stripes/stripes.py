"""HARVEST's striped rectangle against every held list, by the highest channel alone. Question and marks in CHECKS.txt.
   nice -n 19 python3 -B analysis/harvest-stripes/stripes.py SCRATCH known > analysis/harvest-stripes/known.txt     GOLDEN and the planted pieces (M1, M2)
   the same with "harvest" > harvest.txt     HARVEST and its 20 rearrangements (M3), only if both marks are met
   the same with "trial"                     planted pieces of another seed, for trying the program
   (numpy, scipy, gcc; one process, under 3 GB; project folder. SCRATCH holds the compiled part.)"""
import colorsys, ctypes, glob, os, re, subprocess, sys, time
import numpy as np
from scipy.stats import rankdata
SC, MODE = sys.argv[1:3]; HERE = "analysis/harvest-stripes/"; C = "viewer/composites/"; T0 = time.time()
so = os.path.join(SC, "search.so"); subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", HERE + "search.c", "-o", so, "-lm"], check=True)
lib = ctypes.CDLL(so); lib.detail.restype = ctypes.c_float
ptr = lambda a: a.ctypes.data_as(ctypes.c_void_p) if a.flags.c_contiguous else sys.exit("array not in row order")
say = lambda *a: print(*a, flush=True)

# sources
rd = lambda p: np.fromfile(p, np.uint8).reshape(-1, 3)
z = dict(np.load("analysis/shared-sources/set.npz"))
z["HARVEST"] = rd(C + "one-offs/harvest.rgb").reshape(700, 750, 3)[:, np.arange(750) % 15 != 8]; z["GOLDEN"] = rd(C + "one-offs/golden.rgb").reshape(769, 769, 3)     # whole; in the set the places of a second picture are emptied
groups = {}
for p in glob.glob(C + "**/*.rgb", recursive=True):
    d, n = os.path.split(p[len(C):]); n = n[:-4]; m = re.fullmatch(r"(.*?)-?(\d+)(b?)", n)
    if n in ("root", "relock", "harvest"): continue
    if d in ("series", "belt", "brine", "brother") and m: groups.setdefault((d + " " + m[1]).strip(), []).append(((int(m[2]), m[3]), p))
    else: groups[(d + " " + n).strip()] = [((0, ""), p)]
cols, names, start, files = [], [], [0], 0
for n in sorted(groups):
    a = np.concatenate([rd(p).max(1) for _, p in sorted(groups[n])]); files += len(groups[n]); names.append(n); cols.append(a); start.append(start[-1] + len(a))
for n in z:
    if n.startswith(("HARVEST", "DEPTH", "RELOCK")): continue
    a = np.clip(z[n], 0, 255).astype(np.uint8).max(2).T.reshape(-1); names.append(n + ", columns"); cols.append(a); start.append(start[-1] + len(a))
x = np.concatenate(cols); del cols; start = np.array(start); n0, n1 = start[:-1], start[1:]
say("lists", len(names), "from", files, "files and the columns of known pictures |", len(x), "colors")
cs = np.zeros(len(x) + 1, np.uint32); np.cumsum(x, dtype=np.uint32, out=cs[1:])                     # wraps around; differences stay right
mean = lambda lo, w: (cs[lo + w] - cs[lo]).astype(np.float32) / w
ng = len(x) // 48; g = np.zeros(ng, np.float32); c = np.arange(1, ng - 1) * 48; g[1:-1] = mean(c - 48, 96)
l0, l1 = -(-(n0 + 48) // 48), (n1 - 48) // 48; l1 = np.minimum(np.maximum(l1, l0), ng - 1); l0, l1 = l0.astype(np.int64), l1.astype(np.int64)
Ds = np.concatenate([np.arange(50, 3000), np.arange(3000, 12001, 2)]); Ds = np.repeat(np.concatenate([Ds, -Ds]), 3).astype(np.int32); Fs = np.tile(np.array([0, 1 / 3, 2 / 3], np.float32), len(Ds) // 3)
where = lambda t: int(np.searchsorted(n1, t, "right"))
rank = lambda a: (lambda r: (r - r.mean(-1, keepdims=True)) / np.maximum(r.std(-1, keepdims=True), 1e-9))(rankdata(a, axis=-1))
off = lambda a: a - a.mean(1, keepdims=True)
unit = lambda a: (a / np.sqrt((a ** 2).sum())).astype(np.float32)

def planted(k, seed, fixed_light=False):
    rng = np.random.default_rng(seed); L = ["series dual", "series locus", "series breadth", "series fend", "one-offs stem", "one-offs cullet", "clips point", "one-offs diagonal"]; out, li = [], 0; h, w = 99, 74
    while len(out) < k:
        nm = L[li % 8]; li += 1; key = groups[nm]; a = np.concatenate([rd(p) for _, p in sorted(key)]); i = names.index(nm)
        for _ in range(4000):
            W, sr, sc = int(rng.integers(300, 2001)), int(rng.integers(1, 5)), int(rng.integers(1, 5)); fy, fx = rng.uniform(0, 1, 2); D = W * sr
            if D > 12000 or 101 * D + 76 * sc >= len(a): continue
            t = int(rng.integers(0, len(a) - 100 * D - 75 * sc)); p = a[t + np.arange(h + 1)[:, None] * D + np.arange(w + 1)[None] * sc].astype(np.float32)
            p = p[:-1] * (1 - fy) + p[1:] * fy; p = p[:, :-1] * (1 - fx) + p[:, 1:] * fx; up = bool(rng.integers(2)); hue, sat, rule, gam, gain = rng.uniform(0, 1), float(np.exp(rng.uniform(np.log(.4), np.log(2.5)))), len(out) % 2 == 0, rng.uniform(.6, 1.7), rng.uniform(.7, 1)
            m = p.max(2)
            if m.mean(1).std() < 15 or off(m).std() < 2: continue
            def one(c):
                if fixed_light: H, l, S = colorsys.rgb_to_hls(*c); return colorsys.hls_to_rgb((H + hue) % 1, l, min(1, S * sat))
                H, S, V = colorsys.rgb_to_hsv(*c)
                if rule: S = 1 - min(.14 * V + 7.8 / 255, V) / max(V, 1e-6)
                return colorsys.hsv_to_rgb((H + hue) % 1, min(1, S * sat) if not rule else S, V)
            q = np.array([[one(c) for c in r] for r in p / 255.]); q = 255 * gain * np.clip(q, 0, 1) ** gam
            if up: q = q[::-1]
            two = [np.clip(q + rng.normal(0, 1.5, q.shape), 0, 255).round().max(2).astype(np.float32) for _ in range(2)]
            true = start[i] + t + (49 + fy) * D + (36.5 + fx) * sc
            out.append((f"planted {nm} W{W} rows {sr} cols {sc}{' upside down' if up else ''} | saturation {'fixed rule' if rule else 'x %.2f' % sat}, curve {gam:.2f}, gain {gain:.2f}", *two, true, -D if up else D, sc)); break
    return out

def search(T, ban=()):
    """T: (name, copy 1, copy 2 or None, true middle, true row step, column step). Prints one line for each."""
    h, w = T[0][1].shape; K = len(T); mid = (h - 1) / 2; rf = (np.arange(h) - mid).astype(np.float32); odd, even = np.arange(1, h, 2), np.arange(0, h, 2)
    ten = odd[np.linspace(0, len(odd) - 1, 10).round().astype(int)]
    M = np.stack([a.mean(1) for _, a, *_ in T]); m = M[:, ten] - M[:, ten].mean(1, keepdims=True); m = (m / np.sqrt((m ** 2).sum(1, keepdims=True))).astype(np.float32, order="C"); r10 = rf[ten].copy()
    ok = np.array([not n.split(" ", 1)[-1].startswith(ban) and not n.startswith(ban) if ban else True for n in names]); a0, a1 = l0[ok].copy(), l1[ok].copy()
    V, P = [], []
    for i in range(0, len(Ds), 600):
        d = Ds[i:i + 600].copy(); e = Fs[i:i + 600].copy(); v = np.empty((len(d), K, 16), np.float32); p = np.empty((len(d), K, 16), np.int64)
        lib.sieve(ptr(g), len(a0), ptr(a0), ptr(a1), K, ptr(m), ptr(r10), len(d), ptr(d), ptr(e), ctypes.c_float(mid), ctypes.c_float(4), ptr(v), ptr(p)); V.append(v); P.append(p)
        if i % 9000 == 0: print("  sieve", i, "of", len(Ds), "%.0f s" % (time.time() - T0), file=sys.stderr, flush=True)
    V, P = np.concatenate(V), np.concatenate(P); res = []
    for k, (name, A, A2, true, Dt, sct) in enumerate(T):
        p = P[:, k].reshape(-1); d = np.repeat(Ds, 16); e = np.repeat(Fs, 16); q = p >= 0; p, d, e = p[q], d[q], e[q]
        mo = M[k, odd] - M[k, odd].mean(); at = lambda q: g[np.clip(p[:, None] + np.round((rf[odd][None] + q) * d[:, None] / 48).astype(int), 0, ng - 1)]; X = (1 - e[:, None]) * at(0) + e[:, None] * at(1); X = X - X.mean(1, keepdims=True); r = X @ mo / np.sqrt((X ** 2).sum(1) * (mo ** 2).sum() + 1e-9)
        keep, seen = [], {}
        for j in np.argsort(-r):
            t = p[j] * 48
            if any(abs(t - t2) <= 200 and abs(int(d[j]) - d2) <= 3 for t2, d2 in seen.get(t // 1000, []) + seen.get(t // 1000 - 1, []) + seen.get(t // 1000 + 1, [])): continue
            seen.setdefault(t // 1000, []).append((t, int(d[j]))); keep.append(j)
            if len(keep) == 300: break
        ro, re_ = rank(M[k, odd]), rank(M[k, even]); yo, y1 = unit(off(A)[odd]), unit(off(A)[even]); y2 = unit(off(A2)[even]) if A2 is not None else None; cand = []
        dt, dd, ds, df = [v.reshape(-1) for v in np.meshgrid(np.arange(-72, 73, 12), np.arange(-2, 3), np.arange(1, 5), np.arange(0, 1, .2), indexing="ij")]
        for j in keep:
            t, D = int(p[j]) * 48, int(d[j]); L = where(t); W_ = w * ds[:, None]; lo = t + dt[:, None] + np.round(rf[odd][None] * (D + dd)[:, None]).astype(int) - W_ // 2; lo2 = lo + (D + dd)[:, None]
            good = (np.minimum(lo.min(1), lo2.min(1)) >= n0[L]) & ((np.maximum(lo, lo2) + W_).max(1) < n1[L])
            if not good.any(): continue
            lo, lo2, W_, e2 = lo[good], lo2[good], W_[good], df[good][:, None]; mm = (1 - e2) * (cs[lo + W_] - cs[lo]).astype(np.float32) / W_ + e2 * (cs[lo2 + W_] - cs[lo2]).astype(np.float32) / W_; s = (rank(mm) * ro).mean(1); b = int(s.argmax()); ii = np.nonzero(good)[0][b]
            bt, bD, bs, bf = ctypes.c_long(), ctypes.c_int(), ctypes.c_int(), ctypes.c_float(); rows = rf[odd].copy()
            f = lib.detail(ptr(x), ctypes.c_long(n0[L]), ctypes.c_long(n1[L]), ctypes.c_long(t + int(dt[ii])), D + int(dd[ii]), len(odd), w, ptr(rows), ptr(yo), ctypes.byref(bt), ctypes.byref(bD), ctypes.byref(bs), ctypes.byref(bf))
            if f > -2: cand.append((float(s[b]), float(f), bt.value, bD.value, bs.value, L, bf.value))
        line = []
        for way, key in (("A", 0), ("B", 1)):
            so_, fo, t, D, s, L, f0 = max(cand, key=lambda c: c[key]); idx = t + np.round(rf[:, None] * D).astype(int) - round((w - 1) / 2 * s) + np.arange(w)[None] * s; inside = min(idx.min(), idx.min() + D) >= n0[L] and max(idx.max(), idx.max() + D) < n1[L]; best = -2
            def piece(f, e): get = lambda i: x[np.clip(i, 0, len(x) - 1)].astype(np.float32); one = lambda i: (1 - e) * get(i) + e * get(i + s); return (1 - f) * one(idx) + f * one(idx + D)
            for f in np.arange(max(0, f0 - .25), min(1, f0 + .25) + .001, .05):
                for e in np.arange(-.5, .51, .1): v = float((unit(off(piece(f, e))[odd] + 1e-9) * yo).sum()); (best, bestf, beste) = max((best, *((bestf, beste) if best > -2 else (0, 0))), (v, f, e))
            fo = best; src = piece(bestf, beste); av = float((rank(src.mean(1)[even]) * re_).mean()); u = unit(off(src)[even] + 1e-9); d1 = float((u * y1).sum()); d2 = float((u * y2).sum()) if y2 is not None else d1
            hit = av >= .95 and d1 >= .3 and d2 >= .3 and inside; place = true is not None and abs(D - Dt) <= 1 and abs(t + bestf * D + beste * s - true) <= w * sct
            line.append(dict(way=way, list=names[L], t=int(t - n0[L]), D=D, s=s, f=bestf, odd=so_, fo=fo, av=av, d1=d1, d2=d2, hit=hit, place=place))
        res.append((name, line)); say(name + ("" if true is None else " || true place %d, row step %d" % (true - n0[where(true)], Dt)))
        for l in line: say("   {way}: {list} {t} row step {D} column step {s}, {f:.2f} of a row | chosen on averages {odd:.3f}, detail {fo:.3f} | unused rows: averages {av:.3f}, detail {d1:.3f} and {d2:.3f}".format(**l), "| marks met" if l["hit"] else "| marks not met", "" if true is None else "| right place" if l["place"] else "| wrong place")
    return res
found = lambda r: any(l["hit"] and l["place"] for l in r[1])
if MODE == "trial":
    r = search(planted(8, 100)); say("found", sum(map(found, r)), "of", len(r), "| %.0f s" % (time.time() - T0))
if MODE == "known":
    G = z["GOLDEN"]; G = np.clip(G, 0, 255).astype(np.uint8).max(2)[0:104:2, 643:769:2].astype(np.float32)
    r = search([("GOLDEN's rectangle", G, None, None, None, 4)], ("GOLDEN", "golden")); m1 = any(l["hit"] and l["list"] == "series dual" and abs(l["D"] - 3076) <= 1 and l["s"] == 4 for l in r[0][1]); say("M1:", "met" if m1 else "NOT met")
    P1, P2 = planted(24, 1), planted(8, 2, True); r = search(P1 + P2); n = sum(map(found, r[:24])); say("M2: found", n, "of 24:", "met" if n >= 18 else "NOT met"); say("extra, fixed lightness: found", sum(map(found, r[24:])), "of 8")
    say("%.0f s" % (time.time() - T0))
if MODE == "harvest":
    H = z["HARVEST"].max(2)[39:138, 36:110].astype(np.float32); E = z["DEPTH"][39:138, 36:110]; shown = (E >= 0).all(2); E = E.max(2).astype(np.float32); E[~shown] = H[~shown]
    if np.abs(H - E)[shown].mean() > 2: sys.exit("HARVEST and DEPTH do not agree")
    say("DEPTH not shown at", int((~shown).sum()), "pixels, filled from HARVEST | difference %.2f levels" % np.abs(H - E)[shown].mean()); rng = np.random.default_rng(3); T = [("HARVEST's rectangle", H, E, None, None, 4)]
    for i in range(20): o = np.concatenate([(b if rng.integers(2) else b[::-1]) for b in (np.arange(99).reshape(9, 11)[j] for j in rng.permutation(9))]); T.append(("rearranged %d" % (i + 1), H[o], E[o], None, None, 4))
    r = search(T); sc = lambda q: max(min(l["d1"], l["d2"]) for l in q[1]); top = max(map(sc, r[1:])); hit = any(l["hit"] and min(l["d1"], l["d2"]) > top for l in r[0][1])
    say("M3: detail on unused rows %.3f, in the 20 rearrangements at most %.3f:" % (sc(r[0]), top), "HIT" if hit else "no source found"); say("%.0f s" % (time.time() - T0))
