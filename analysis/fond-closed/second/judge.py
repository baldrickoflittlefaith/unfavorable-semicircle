"""Second check, questions 2 to 4: the runs of closed.py judged with the own program's order, body and colors. Run: python3 judge.py WORK      WORK/fond holds ten starts on the whole list"""
import sys; from own import *
from scipy.ndimage import label
W = pathlib.Path(sys.argv[1]); c = colors(); U, ok = usable(c); BODY, _ = body(); EB = edges_of(BODY); RB = np.sort(RANK[tuple(EB[:, :4].T)]); LOW = OR[:, 1:]; AXIS = OR[:, 0]
def load(name):
    r = [np.load(W / name / f"run-{s}.npz") for s in range(10)]; o = np.stack([x["own"] for x in r]); w = np.stack([x["wd"] for x in r]); v = np.where(o >= 0, 2 * o + w, -1); out = np.full(v.shape[1], -1)
    for i in range(v.shape[1]):
        u, n = np.unique(v[:, i], return_counts=True); j = n.argmax()
        if n[j] >= 9 and u[j] >= 0: out[i] = u[j]
    ins = np.stack([np.unpackbits(x["inside"])[:65 ** 3] for x in r]).mean(0).reshape(65, 65, 65) >= .5
    return np.where(out >= 0, out // 2, -1), out % 2, ins, [int((x >= 0).sum()) for x in o]
def ring(rank, side):                                     # corners 1 to 4 of placed squares, middles of the boxes from black; the way round is that of own.txt: 3 for the low side inside, 5 for the high side
    a = AXIS[rank]; P = np.empty((len(rank), 4, 3))
    for b in range(3): m = a == b; P[m] = LOW[rank[m]][:, None] + RINGS[b][0] - np.array([0 if x == b else 1 for x in range(3)]) + .5
    return (P - BLACK)[np.arange(len(rank))[:, None], WAYS[np.where(side == 0, WAY0, WAY1)]]
def off(own, side, i, U=U, ok=ok):                        # distance in boxes between the colors of squares i and their predicted corners; 99 without prediction
    d = np.full((len(i), 6), 99.); m = own[i] >= 0; P = ring(own[i][m], side[i][m])[:, SIX]; al = (P * U[i][m]).sum(2); d[m] = np.where(al > 0, np.sqrt(np.maximum((P ** 2).sum(2) - al ** 2, 0)), 98); return d[ok[i]]
def fit(t, own, side, i, U=U, ok=ok):                     # placed squares by whether their own colors agree with the place
    i = i[(own[i] >= 0) & ok[i].any(1)]; m = np.array([np.median(off(own, side, np.array([j]), U, ok)) for j in i]); print(f"   {t}: placed with a usable color {len(i)}; median distance of their colors under 1 box {(m < 1).sum()} ({np.mean(m < 1):.3f}), over 1.5 {(m > 1.5).sum()}, over 3 {(m > 3).sum()}")
def edges(I): return np.sort(RANK[tuple(edges_of(I)[:, :4].T)])
full, sf, Ifull, single = load("fond"); lit = ok.any(1); best = []
for a in range(8):                                        # which way round belongs to which side, from the whole run
    WAY0 = WAY1 = a; best.append([np.median(off(full, sf, np.where((sf == s) & (full >= 0))[0])) for s in (0, 1)])
WAY0, WAY1 = np.argmin(np.array(best), 0); print("way round for the two sides", WAY0, WAY1)
print(f"whole list, repeated: placed {(full >= 0).sum()}, single starts {min(single)} to {max(single)}; of these with a usable color {((full >= 0) & lit).sum()}; colors within one box {np.mean(off(full, sf, np.where(lit)[0]) < 1):.3f}; squares of the published body found {np.isin(RB, edges(Ifull)).mean():.4f}")
fit("whole list", full, sf, np.arange(7600)); print("\n2. PLANTED FAULTS")
for name in ("mix", "mixrun", "video"):
    if not (W / name / "run-9.npz").exists(): continue
    l = np.load(W / name / "list.npz"); own, sd, I, si = load(name); f = l["foreign"]; g = np.setdiff1d(np.arange(7600), f); u, k = usable(l["c"]); E = edges(I)
    print(f"{name}: single starts {min(si)} to {max(si)}; placed by 9 of 10: {(own >= 0).sum()}; foreign squares {np.mean(own[f] >= 0):.3f} of {len(f)}, the others {np.mean(own[g] >= 0):.3f}; closed surface {len(E)} squares; corners inside {I.sum()}")
    x = lambda i: off(own, sd, i, u, k); y = x(f); z = x(g); print(f"   placed colors, distance from their boxes, median: foreign {np.median(y[y < 90]) if (y < 90).any() else -1:.2f}, others {np.median(z[z < 90]):.2f}; within one box, of all: foreign {np.mean(y < 1):.3f}, others {np.mean(z < 1):.3f}")
    fit("foreign", own, sd, f, u, k); fit("others", own, sd, g, u, k)
    if name == "video": t = full; body_ = RB
    else: t = l["true1"]; body_ = np.sort(t); print(f"   foreign squares placed where their own body has them {np.mean(own[f] == l['true4'][f]):.3f}; grid corners inside: true {l['in1'].sum()}, both {(l['in1'].reshape(I.shape) & I).sum()}")
    a, b = t[f][t[f] >= 0].min(), t[f][t[f] >= 0].max(); s = lambda e: e[(e >= a) & (e <= b)]
    print(f"   others on the right edge {np.mean(own[g] == t[g]):.3f}; squares of the right body found {np.isin(body_, E).mean():.3f}, squares found that are right {np.isin(E, body_).mean():.3f}" + ("" if name == "mix" else f"; in the disturbed part {np.isin(s(body_), E).mean():.3f} of {len(s(body_))} and {np.isin(s(E), body_).mean():.3f} of {len(s(E))}"))
print("\n3. HIDDEN")
for name in ("scattered", "gaps", "runa", "runb", "runc"):
    if not (W / name / "run-9.npz").exists(): continue
    h = np.load(W / name / "list.npz")["blank"]; own, sd, I, si = load(name); d = off(own, sd, h); E = edges(I); st = np.load(W / name / "fond-fill.npz")["face"] if (W / name / "fond-fill.npz").exists() else np.load(W / name / "fond-place.npz")["face"]
    print(f"{name}: hidden {len(h)}, usable colors in them {len(d)}, hidden squares in the starting places {np.isin(h, st).sum()}; placed in all {(own >= 0).sum()}, single {min(si)} to {max(si)}; hidden squares placed {np.mean(own[h] >= 0):.3f}; hidden colors within one box {np.mean(d < 1):.3f} (of the predicted ones {np.mean(d[d < 90] < 1) if (d < 90).any() else 0:.3f}, median {np.median(d[d < 90]) if (d < 90).any() else -1:.2f})")
    m = full[h] >= 0; q = h[m]; mid = lambda r: LOW[r] + .5 * np.eye(3)[AXIS[r]]; e = np.where(own[q] >= 0, np.linalg.norm(mid(own[q]) - mid(full[q]), axis=1), 99); r = full[q]
    print(f"   against the whole run: same edge {np.mean(e == 0):.3f}, within one box {np.mean(e <= 1):.3f} of {len(q)}; squares of the body at these places found {np.isin(r, E).mean():.3f}")
    if name == "gaps":
        z = np.split(h, np.where(np.diff(h) > 1)[0] + 1)
        for L in (10, 30): x = np.concatenate([a for a in z if len(a) == L]); d = off(own, sd, x); y = full[x][full[x] >= 0]; print(f"   stretches of {L}: {len(x) // L}, placed {np.mean(own[x] >= 0):.3f}, hidden colors within one box {np.mean(d < 1):.3f} of {len(d)}, squares of the body found {np.isin(y, E).mean():.3f}")
    if name.startswith("run"): p = np.isin(full[h], E); print("   squares of the body found, by thirds of the stretch:", [round(float(np.mean(p[j:j + 100][full[h][j:j + 100] >= 0])), 3) for j in (0, 100, 200)], "| of those the closed surface has at these places, right:", (lambda e: f"{np.isin(e, RB).mean():.3f} of {len(e)}")(E[(E >= r.min()) & (E <= r.max())]))
    if name == "scattered":
        first = np.zeros(7600, bool); first[np.load(W / "fond-fill.npz")["face"]] = True
        for t, v in (("among the 4,220 placed at first", first[h]), ("not among them", ~first[h])): d = off(own, sd, h[v]); print(f"   {t}: {v.sum()} squares, placed {np.mean(own[h[v]] >= 0):.3f}, hidden colors within one box {np.mean(d < 1):.3f} of {len(d)}")
z = np.load(W / "fond-fill.npz")["face"]; h = np.sort(np.random.default_rng(7).permutation(z)[:len(z) // 10]); g = ok[h]; no = np.diff(np.r_[0, (~lit).astype(int), 0]); print("the published 422 hidden squares: corners with a usable color", int((g[:, 0] | g[:, 5]).sum() + g[:, 1].sum() + (g[:, 2] | g[:, 3]).sum() + g[:, 4].sum()), "| most squares in a row without a usable color in FOND:", int((np.where(no < 0)[0] - np.where(no > 0)[0]).max()))
print("\n4. ARMS"); D = distance_transform_edt(BODY); X = np.argwhere(BODY); mid_ = X[D[BODY] >= D.max() - 1e-9].mean(0); print("deepest point", mid_.round(1), "depth %.1f boxes" % D.max()); dist = np.linalg.norm(np.stack(np.indices(BODY.shape), -1) - mid_, axis=-1); six = np.ones((3, 3, 3), bool); keep = {}
for r in range(8, 25):
    lab, m = label(BODY & (dist > r)); n = np.bincount(lab.ravel())[1:]; big = np.where(n >= 60)[0] + 1; t = []
    for j in big: x = np.argwhere(lab == j); s = np.sqrt(np.linalg.eigvalsh(np.cov(x.T))); t.append(s[0] / s[1])
    keep[r] = (lab, big); print(f"   outside {r} boxes: {len(big)} parts of 60 or more; corners {n[big - 1].tolist()}; thickness to width {[round(float(v), 2) for v in t]}")
halves = {}
for name, k in (("first", np.arange(3800)), ("last", np.arange(3800, 7600))):
    if not (W / name / "run-9.npz").exists(): continue
    own, sd, I, si = load(name); m = k[(full[k] >= 0) & lit[k]]; E = edges(I); halves[name] = I; q = RB[(RB >= full[k][full[k] >= 0].min()) & (RB <= full[k].max())]; o = np.setdiff1d(RB, q)
    print(f"{name}: single starts {min(si)} to {max(si)}; squares with colors kept, on the edge of the whole run {np.mean(own[m] == full[m]):.3f} of {len(m)}; the body's squares in this half of the order {np.isin(q, E).mean():.3f} of {len(q)}, in the other half {np.isin(o, E).mean():.3f}")
if len(halves) == 2:
    r = max(keep, key=lambda v: (len(keep[v][1]), -v)); lab, big = keep[r]; print(f"   arms outside {r} boxes: share of the squares found from FOND 0 to 3 alone, from FOND 4 to 7 alone, in either")
    F = {a: np.isin(np.arange(len(OR)), edges(I)) for a, I in halves.items()}; rk = RANK[tuple(EB[:, :4].T)]; lo = lab[tuple(EB[:, 1:4].T)]; h = EB[:, 1:4] + np.eye(3, dtype=int)[EB[:, 0]]; hi = lab[tuple(h.T)]; who = np.maximum(lo, hi)
    for j in big: q = rk[who == j]; print(f"      arm {j}: {len(q)} squares, {np.mean(q < full[3800:][full[3800:] >= 0].min()):.2f} of them in FOND 0 to 3; {F['first'][q].mean():.3f}, {F['last'][q].mean():.3f}, {(F['first'] | F['last'])[q].mean():.3f}")
