"""S: repeated sharpening, marks P1 to P5.   nice PYTHON -B analysis/breadth-dither/sharpen.py > analysis/breadth-dither/sharpen.txt"""
import sys; sys.path.insert(0, "analysis/breadth-dither"); from stats import *; from flat import zones; from scipy.ndimage import gaussian_filter as gf, correlate
rng = np.random.default_rng(9); FAM = []; sm = lambda s: (lambda v: (v - v.mean()) / v.std())(gf(rng.normal(size=(128, 1024)), s, mode="wrap"))
for s in ((4, 16), (12, 50), (30, 120)):
    for A in (1, 3, 10, 30, 60):
        for t in ("fixed tint", "slow tint", "separate"):
            o = np.array([rng.uniform(20, 90), rng.uniform(80, 150), rng.uniform(130, 220)]); L = A * sm(s)[..., None]; a = L + o if t == "fixed tint" else L + o + .3 * A * np.stack([sm((30, 120)) for _ in range(3)], 2) if t == "slow tint" else np.stack([A * sm(s) for _ in range(3)], 2) + o; FAM.append((f"{s} height {A} {t}, start colour {np.round(o).astype(int).tolist()}", np.clip(np.rint(a), 0, 255)))
o8 = -np.ones((3, 3)); o8[1, 1] = 9; o4 = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0.]]); I = np.zeros((3, 3)); I[1, 1] = 1
KS = {"9/-1": o8, "5/-1, four neighbours": o4, "(17/-1)/9": I + (o8 - I) / 9, "(9/-1)/5": I + (o4 - I) / 5}
def apply(a, K, n, each):
    for _ in range(n): a = np.stack([correlate(a[..., q], K, mode="nearest") for q in range(3)], 2); a = np.clip(np.rint(a), 0, 255) if each else a
    return np.clip(np.rint(a), 0, 255)
def six(a, tol=.03):
    """six hues with a tolerance of 0.03 of the range, else -2; exact grey = unchanged"""
    lo, hi = a.min(2), a.max(2); r = np.maximum(hi - lo, 1); T = (a - lo[..., None]) / r[..., None]; b = T > .5; bad = (np.abs(T - b) > tol).any(2); return np.where(hi == lo, 6, np.where(bad, -2, states(b.astype(int))))
if __name__ == "__main__":
    REF = (p1(H0), p2(H0), p5(H0)); print("BREADTH", np.round(REF[0], 2).tolist(), np.round(REF[1], 2).tolist(), np.round(REF[2], 2).tolist(), "sets RGCB, GCBn:", [round(zones(H0).get(k, 0), 3) for k in ("RGCB", "GCBn")]); print("filter, passes | pictures with six hues only | meeting P1, P2, P5, all of P1 to P5 | nearest by P1: distance, P1, P2, P5, sets RGCB and GCBn, picture")
    for kn, K in KS.items():
        for each in (1, 0):
            for n in (1, 2, 3, 4, 6, 8, 12):
                c = np.zeros(4, int); six_ok = 0; best = (9,)
                for pn, a in FAM:
                    S = six(apply(a, K, n, each)); 
                    if (S == -2).mean() > .05: continue
                    six_ok += 1; H = spoil(S, rng); a1, b, z = p1(H), p2(H), p5(H); d = max(abs(x - y) for x, y in zip(a1, REF[0])); m = [d < .08, all(.75 < x / y < 1.25 for x, y in zip(b, REF[1])), all(.5 < (x + 1e-9) / y < 2 for x, y in zip(z, REF[2]))]; c[:3] += m
                    if all(m) and max(p3(H).values()) < 5: c[3] += 1
                    if d < best[0]: zz = zones(H); best = (d, np.round(a1, 2).tolist(), np.round(b, 2).tolist(), np.round(z, 2).tolist(), [round(zz.get(k, 0), 3) for k in ("RGCB", "GCBn")], pn)
                print(f"{kn}, {n} {'cut each time' if each else 'cut at the end'} | {six_ok} | {c.tolist()} |", *( [round(best[0], 3), *best[1:]] if six_ok else ["-"]), flush=True)
