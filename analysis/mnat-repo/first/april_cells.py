"""Where do the clips of 10 April 2016 stand in NIL?  Letters only (our own transcripts of both), then colour against BRILL, then the clock of the titles.
  python3 -I april_cells.py PROJECT [april-10-cells.tsv]"""
import csv, re, sys, os, datetime as dt, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import clock_titles as C
P = sys.argv[1] + "/"; R = C.rows(P); seen = set(); T = []
for t, n, _ in R:
    if n not in seen: seen.add(n); T.append((t, n))
L = {int(r["number"]): r["transcript"] for r in csv.DictReader(open(P + "transcripts/twitter/april-10.csv", encoding="utf-8"))}
nil = open(P + "transcripts/nil.txt", encoding="utf-8").read(); nil = "".join(nil.split()); print("NIL letters", len(nil), nil[:60])
t = np.array([x[0] for x in T]); s = [L.get(x[1], "?") for x in T]; cut = [0] + [i + 1 for i in range(len(t) - 1) if t[i + 1] - t[i] > 600] + [len(t)]
print("bursts", [(b - a) for a, b in zip(cut, cut[1:])]); N = np.array(list(nil))
for a, b in zip(cut, cut[1:]):
    q = np.array(s[a:b]); m = np.array([(N[k:k + len(q)] == q).sum() for k in range(len(N) - len(q))]); o = np.argsort(-m)[:3]; print("  burst of", b - a, "no gaps: best places", [(int(i), int(m[i])) for i in o])
# places with skips allowed: piecewise runs
i = 0; place = {}
while i < len(s):
    best = (0, 0, 0); pr = max(place.values()) if place else -1
    for j in range(i + 6, len(s) + 1):
        q = "".join(s[i:j]); k = nil.find(q)
        if k < 0: break
        best = (j - i, k, 1)
    if best[0] >= 6:
        for d in range(best[0]): place[i + d] = best[1] + d
        i += best[0]
    else: i += 1
print("timed clips in exact runs of 6 letters or more:", len(place), "of", len(s)); r = sorted(place.items()); runs = []
for x, y in r:
    if runs and runs[-1][1] + 1 == x and runs[-1][3] + 1 == y: runs[-1][1] = x; runs[-1][3] = y
    else: runs.append([x, x, y, y])
print("runs (first clip, last clip, first cell, last cell):", runs)

# the 264 clips without a time: which cells are free, and does the clock agree?
A, B, _ = C.linear(0); inv = pow(A, -1, C.M); Z = 148804013          # found by clock_titles.py on half of the timed titles
cl = np.array([place[i] for i in sorted(place)]); tm = np.array([t[i] for i in sorted(place)])
def when(n):                                                         # every moment of 10 April, 03:30 to 17:30 UTC, at which the clock gives this title
    r = range(-(-n * C.M // 1000000), -(-(n + 1) * C.M // 1000000)); x = np.array([((v - B) * inv - Z) % C.M for v in r], float); d0 = 1460259000 * 1000 % C.M; x = (x - d0) % C.M; return 1460259000 + np.sort(x[x < 14 * 3600e3]) / 1000
fit = {i: when(T[i][1]) for i in place}; exact = {i: v[np.argmin(abs(v - T[i][0] - 2))] for i, v in fit.items() if len(v) and abs(v - T[i][0] - 2).min() < 3}
print("timed clips whose title gives a moment within 3 s:", len(exact), "of", len(place)); ce = np.array([place[i] for i in sorted(exact)]); te = np.array([exact[i] for i in sorted(exact)]); st = np.diff(te)[np.diff(ce) == 1]; print("time between neighbouring cells: middle %.2f s, 5 to 95%%: %.2f to %.2f" % (np.median(st), *np.percentile(st, [5, 95])))
un = sorted(set(L) - {n for _, n in T}); free = [c for c in range(949) if c not in set(place.values())]; print(len(un), "clips without a time;", len(free), "free cells from", free[0], "to", free[-1])
# chain: the untimed clips in the order of the clock, each step one or more posts of 39 s, letters as in NIL
lo, hi = te[ce <= 111].max(), te[ce >= 384].min(); print("free stretch: cells 112 to 383, %.0f s, %.2f s a cell" % (hi - lo, (hi - lo) / 273)); cand = sorted((x, n) for n in un for x in when(n) if lo < x < hi); print(len(cand), "possible moments there for", len(un), "clips")
# posts fall on a comb: from cell c to c+1 about 39 s.  Follow the comb with dynamic programming over (moment, cell): letter must be NIL's
from collections import defaultdict
def follow(LET, show=False):
    best = {}; order = []
    for x, n in cand:
        for c in range(112, 384):
            if nil[c] != LET[n]: continue
            top = (1, None)
            for q in order[::-1]:
                y, m, d = q
                if x - y > 400: break
                if d < c and best[q][0] >= top[0] and 36 < (x - y) / (c - d) < 44: top = (best[q][0] + 1, q)
            best[(x, n, c)] = top; order.append((x, n, c))
    k = max(best, key=lambda q: best[q][0]); chain = []
    while k: chain.append(k); k = best[k][1]
    return chain[::-1]
chain = follow(L); print("longest chain:", len(chain), "moments,", len({q[1] for q in chain}), "different clips of", len(un), "; cells", chain[0][2], "to", chain[-1][2])
rng = np.random.default_rng(0)
for _ in range(3): v = [L[n] for n in un]; rng.shuffle(v); q = follow(dict(zip(un, v))); print("   control, letters shuffled among these clips:", len({a[1] for a in q}), "different clips")
# one table of all clips; a clip the chain uses twice keeps the moment nearer the comb
comb = np.polyfit([q[2] for q in chain], [q[0] for q in chain], 3); at = {}
for x, n, c in chain:
    if n not in at or abs(x - np.polyval(comb, c)) < abs(at[n][1] - np.polyval(comb, at[n][0])): at[n] = (c, x, "")
for i, c in place.items(): at[T[i][1]] = (c, exact.get(i, np.nan), str(dt.datetime.fromtimestamp(T[i][0], dt.timezone.utc))[11:19])
# the rest: a free cell between its neighbours, right letter, a moment on the comb
for i, (t0, n) in enumerate(T):
    if n in at: continue
    v = when(n); x = v[np.argmin(abs(v - t0))]; near = sorted(at.values(), key=lambda q: abs(q[1] - x) if q[1] == q[1] else 9e9)[0]; e = near[0] + round((x - near[1]) / 39.4); used = {q[0] for q in at.values()}
    k = [c for c in (e, e + 1, e - 1) if 0 <= c < 949 and c not in used and nil[c] == L[n]] or [c for c in (e, e + 1) if 0 <= c < 949 and c not in used and nil[c] == "-"]
    print("   timed clip outside a run:", n, L[n], "clock and list differ by %.1f s;" % (x - t0), f"cell {k[0]}, NIL has {nil[k[0]]}" if k else "no free cell")
    if k: at[n] = (k[0], x, str(dt.datetime.fromtimestamp(t0, dt.timezone.utc))[11:19])
for n in un:                                       # untimed clips the chain left out: a letter NIL's list lacks, at a moment on the comb
    if n in at: continue
    used = {q[0] for q in at.values()}; k = [(abs(x - np.polyval(comb, c)), c, x) for x in when(n) for c in range(112, 384) if c not in used and nil[c] in ("-", L[n])]
    k = sorted(q for q in k if q[0] < 4); print("   left out by the chain:", n, L[n], "possible cells", [(c, nil[c], round(float(d), 1)) for d, c, x in k])
    if len(k) == 1: at[n] = (k[0][1], k[0][2], "")
left = [n for n in un if n not in at]; used = {q[0] for q in at.values()}; print("not yet placed:", left, "; free cells:", [c for c in range(949) if c not in used])
# colour, not used so far: BRILL's video of the same number
H = {}; from PIL import Image; im = np.asarray(Image.open(P + "sources/community-wiki/docs/BRILL_composite.full.png").convert("RGB")).astype(float); D = dict(enumerate(im.reshape(-1, 3)[:29000]))
z = np.load(P + "analysis/blends/data/clips-April.npz"); y, u, v = z["whole"].astype(float).T; y = (y - 16) * 255 / 219; u = (u - 128) * 255 / 224; v = (v - 128) * 255 / 224
for s0, q in zip(z["stem"], np.clip(np.stack([y + 1.402 * v, y - .344 * u - .714 * v, y + 1.772 * u], 1), 0, 255)): H[int(str(s0)[1:])] = q
for nm, sel in (("timed", {T[i][1] for i in range(len(T))}), ("untimed", set(un))):
    k = [(at[n][0], n) for n in at if n in sel and at[n][0] in D]; e = np.array([np.abs(H[n] - D[c]).max() for c, n in k])
    o = {d: np.mean([np.abs(H[n] - D[c + d]).max() <= 12 for c, n in k if c + d in D]) for d in (-1000, -100, -20, 20, 100, 1000) }; print(f"colour against BRILL, {nm}: {len(k)} clips, within 12 levels {np.mean(e <= 12):.3f}, middle {np.median(e):.1f}; moved by", {a: round(float(b), 2) for a, b in o.items() if b == b})
if len(sys.argv) > 2:
    with open(sys.argv[2], "w") as f:
        f.write("cell_in_NIL\ttitle\tcharacter\tmoment_from_the_title_UTC\tlisted_time_UTC\n")
        for n, (c, x, l) in sorted(at.items(), key=lambda q: q[1][0]): f.write(f"{c}\t{n}\t{L[n]}\t{dt.datetime.fromtimestamp(x, dt.timezone.utc).strftime('%H:%M:%S.%f')[:-3] if x == x else ''}\t{l}\n")
