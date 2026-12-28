"""Does STEM use one piece again inside a single round, and does BREADTH do the same?  Short stretches of middles against every other place, any size, turned or mirrored.
nice PYTHON -B analysis/turned-shapes/stamps.py > analysis/turned-shapes/stamps.txt      (after breadth_groups.py and stem_squares.py)"""
import sys; sys.path.insert(0, "analysis/turned-shapes"); from common import *; from search import judge
S = (np.load("analysis/turned-shapes/stem-squares.npy")[:, :3] / 100.).astype(np.float32); G = np.concatenate([np.load(f"{TMP}/breadth-{v}-groups.npy")[:-1] for v in (0, 1)]); b = np.where(np.isnan(G[:, 1]), G[:, 3], G[:, 1]); i = np.arange(len(b)); ok = ~np.isnan(b[:, 0]); b = np.stack([np.interp(i, i[ok], b[ok, k]) for k in range(3)], 1).astype(np.float32)
def run(P, name, w, count):
    n = len(P); r = np.random.default_rng(0); i, j = r.integers(0, w, (2, 400)); out = []; R = P[::-1].copy()
    for s in np.linspace(0, n - w, count).astype(int):
        d = np.linalg.norm(P[s + i] - P[s + j], axis=1)
        if d.std() < .3: continue
        for back in (0, 1):
            v = scan(R if back else P, i, j, d, n - w); own = n - s - w if back else s; v[max(0, own - w):own + w] = -1; hits = 0; first = None
            while hits < 60:
                k = int(v.argmax()); c = float(v[k])
                if c < .85: break
                f = judge(P[s:s + w], (R if back else P)[k:k + w])
                if f["held"] < .9 or min(f["sv"]) < .8 * f["scale"] and f["spread"][2] > .5: v[k] = -1; hits += .1; continue
                q = n - k - w if back else k; first = first or (q, round(c, 3), round(f["held"], 3), round(f["scale"], 2), round(f["angle"]), f["mirror"]); hits += 1; v[max(0, k - w // 2):k + w // 2] = -1
            top = float(v.max()) if first is None else first[1]; out.append((int(s), back, int(hits) if first else 0, first, top))
    yes = [o for o in out if o[2]]; print(f"{name}, stretches of {w}: {len({o[0] for o in yes})} of {len({o[0] for o in out})} come again (held-out share over 0.9); highest agreement of distances, middle stretch {np.median([o[4] for o in out]):.3f}"); return out
for w in (256, 512, 1000):
    o = run(S, "STEM", w, 96); [print("    from", x[0], "backwards" if x[1] else "forwards", "times", x[2], "first at, agreement, held-out, size, turn, mirrored:", x[3]) for x in o if x[2] and w == 512]
    run(b, "BREADTH", w, 96)
