"""Steps 3 to 5 and 9, or with "free" as first argument step 6.   PY -B analysis/copied-parts/main.py [free] NAME ...   One line per picture and block size is added to main.tsv / free.tsv, the finds to main.txt / free.txt"""
import sys, time; sys.path[:0] = ["analysis/copied-parts"]
from lib import *; from pics import load
TOL[0] = 2.0001 if sys.argv[1:2] == ["free"] else TOL[0]; free = sys.argv[1:2] == ["free"]; names = sys.argv[2:] if free else sys.argv[1:]; P = load(); POS = ALL144 if free else ALL16; nm = "free" if free else "main"
def planted(f, ok, dotted, side, mix, rng):
    "a turned square of the picture laid elsewhere on it: new picture, position, move, middle and turned middle"
    h, w = f.shape; pos = ALL16[rng.integers(16)]; M = matrix(*pos); c = np.array([rng.uniform(side / 2, h - side / 2), rng.uniform(side / 2, w - side / 2)]) // 1 + .5
    for _ in range(99):
        m = np.array([rng.uniform(side / 2, h - side / 2), rng.uniform(side / 2, w - side / 2)]) // 1 + .5
        if abs(m - c).max() >= min(side, min(h, w) - side) * .8: break
    y, x = np.mgrid[:h, :w]; z = np.stack([y - m[0], x - m[1]], -1) @ np.linalg.inv(M).T; I = (abs(z) < side / 2).all(2); q = np.round(z[I] + c).astype(int); r, s = np.clip(q[:, 0], 0, h - 1), np.clip(q[:, 1], 0, w - 1)
    g = f.copy(); g[I] = np.where(ok[r, s], (1 - mix) * f[I] + mix * f[r, s], f[I]); return g, pos, (m - M @ c) % np.array(f.shape)
def back(pos, t, shape): p = pos if pos[0] else (0, -pos[1] % 360); return p, (-np.linalg.inv(matrix(*pos)) @ t) % np.array(shape)
for name in names:
    f, ok, dotted = P[name]
    for B, ST, need in sizes(f.shape):
        t0 = time.time(); S, K, fl, out = usable(f, ok, dotted, B, ST); line = [name, B, len(K), out["notshown"], out["flat"], out["even"]]
        if len(K) < 5: say = line + ["cannot be judged: too few blocks"]
        else:
            R = search(S, S, K, B, ST, fl, POS); null = []
            for T in altered(f, ok, dotted, 60): null.append(search(S, T, K, B, ST, fl, POS)[0][0])
            top = R[0]; plain = max(r[0] for r in R if not r[1][0]); mir = max(r[0] for r in R if r[1][0]); lim = max(need - 1, max(null)); other = mir if not top[1][0] else plain; ok1 = top[0] > lim and top[0] > other
            with open(OUT + nm + ".txt", "a") as L:
                print(f"{name}, blocks of {B}: judged {len(K)}, left out {out}; altered pictures: cut at most {max(null[:30])}, stretched at most {max(null[30:])}; best as it is {plain}, mirrored {mir}", file=L)
                for r in R[:4]: print(f"    {r[0]} agree: {'mirrored, ' if r[1][0] else ''}turned {r[1][1]}, move {np.round(r[2], 1) if r[2] is not None else '-'}, likeness {r[3]:.2f}, blocks {r[4][:12]}", file=L)
            res = {}
            if not free:
                rng = np.random.default_rng(7)
                for side, mix in ((64, 1), (96, 1), (128, 1), (160, 1), (128, .5), (128, .25)):
                    if side > min(f.shape) * .75: res[side, mix] = "-"; continue
                    hit = 0
                    for _ in range(8):
                        g, pos, t = planted(f, ok, dotted, side, mix, rng); S2, K2, fl2, _o = usable(g, ok, dotted, B, ST)
                        for p, u in ((pos, t), back(pos, t, f.shape)):
                            r = search(S2, S2, K2, B, ST, fl2, [p])[0]; H = np.array(f.shape)
                            if r[0] > lim and (abs((r[2] - u + H / 2) % H - H / 2) <= 2).all(): hit += 1; break
                    res[side, mix] = hit
            say = line + [top[0], ("m" if top[1][0] else "") + str(top[1][1]), " ".join(f"{v:.0f}" for v in top[2]) if top[2] is not None else "-", f"{top[3]:.2f}", max(null[:30]), max(null[30:]), plain, mir, "PASS" if ok1 else "-"] + list(res.values())
        print(*say, sep="\t", file=open(OUT + nm + ".tsv", "a")); print(*say, f"{time.time() - t0:.0f} s", flush=True)
