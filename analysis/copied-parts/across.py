"""Step 8: the blocks of every picture in every other picture   -> across.tsv (one line per pair), across.txt (summary)"""
import sys, time; sys.path[:0] = ["analysis/copied-parts"]
from lib import *; from pics import load
import pictures; from fix import load as full
P = load(); Q = pictures.pictures(); a = full()["DEPTH"].astype(np.float32); P["DEPTH (control)"] = raw(np.where(a.min(2, keepdims=True) < 0, np.nan, a)); a = full()["HARVEST"].astype(np.float32); P["HARVEST whole (control)"] = raw(np.where(a.min(2, keepdims=True) < 0, np.nan, a))
U = {}
def blocks(n, B, ST):
    if (n, B, ST) not in U: U[n, B, ST] = usable(*P[n], B, ST)[:3]
    return U[n, B, ST]
big = lambda n: min(P[n][0].shape) >= 160 or n.startswith("DEPTH")
for t in (sys.argv[1:] or P):
    if min(P[t][0].shape) < 32: continue
    t0 = time.time(); rows = []; nulls = []; T = torch.tensor(feature(*P[t]), device=DEV); N = list(altered(*P[t], 2, 5))
    for s in P:
        if s == t or min(P[s][0].shape) < 32: continue
        B = 48 if big(s) and big(t) else 32; ST, need = (B // 2, 5) if big(s) else (8, 20); S, K, _ = blocks(s, B, ST); fl = blocks(t, B, B // 2 if big(t) else 8)[2] / 4
        if len(K) < need: continue
        r = search(S, T, K, B, ST, fl, ALL16, False)[0]; n = [search(S, x, K, B, ST, fl, ALL16, False)[0][0] * 5 / need for x in N]; nulls += n; rows.append([t, s, B, len(K), r[0], ("m" if r[1][0] else "") + str(r[1][1]), " ".join(f"{v:.0f}" for v in r[2]) if r[2] is not None else "-", f"{r[3]:.2f}", need, max(n)])
    lim = max(nulls + [4.99])
    with open(OUT + "across.tsv", "a") as L:
        for r in rows: print(*r, f"{lim:.1f}", "PASS" if r[4] * 5 / r[8] > lim else "-", sep="\t", file=L)
    rows.sort(key=lambda r: -r[4] / r[8]); s = f"{t}: {len(rows)} sources, limit {lim:.1f} (in units of 5 blocks of half step); passes: {[(r[1], r[4], r[5], r[6], r[7]) for r in rows if r[4] * 5 / r[8] > lim]}; best other: {[(r[1], r[4], r[5], r[6], r[7]) for r in rows if r[4] * 5 / r[8] <= lim][:2]}  {time.time() - t0:.0f} s"; print(s, flush=True); print(s, file=open(OUT + "across.txt", "a"))
