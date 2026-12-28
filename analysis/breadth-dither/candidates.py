"""Step 2: every candidate on the same 48 pictures by us, marks P1 to P5.   nice PYTHON -B analysis/breadth-dither/candidates.py > analysis/breadth-dither/candidates.txt"""
import sys; sys.path.insert(0, "analysis/breadth-dither"); from stats import *; from dither import *; from scipy.ndimage import gaussian_filter as gf
rng = np.random.default_rng(5); Y, X = np.mgrid[:128, :1024]; FAM = []
sm = lambda s: (lambda v: (v - v.mean()) / v.std())(gf(rng.normal(size=(128, 1024)), s, mode="wrap"))
for s in ((4, 16), (12, 50), (30, 120)):
    for A in (.05, .15, .5, 3, 20):
        for t in ("fixed tint", "slow tint", "separate"):
            o = rng.random(3); L = A * sm(s)[..., None]; a = L + o if t == "fixed tint" else L + o + .3 * np.stack([sm((30, 120)) for _ in range(3)], 2) if t == "slow tint" else np.stack([A * sm(s) for _ in range(3)], 2) + o; FAM.append((f"{s} height {A} {t}", a, A))
for k in (.45, .5, .55): FAM.append((f"ramp {k} a row", (k * Y + .01 * X)[..., None] + 2 * sm((12, 50))[..., None] + rng.random(3), 99))
off = 100                                                              # whole steps added, so that nothing is cut at 0
C = {f"error diffusion, {k}{', there and back' if s else ''}": (lambda a, k=k, s=s: steps(a + off, k, s)) for k in KER for s in (0, 1)}
C.update({"GIMP's way, 8 corner colours": lambda a: gimp(np.clip(a, 0, 1)) , "GIMP's way, Windows 16": lambda a: gimp(np.clip(a, 0, 1), VGA), "Floyd-Steinberg, Windows 16": lambda a: diffuse(np.clip(a, 0, 1), VGA), "three below, Windows 16": lambda a: diffuse(np.clip(a, 0, 1), VGA, "three below, equal")})
for n in (2, 4, 8):
    for o in (0, 1): C[f"ordered {n} x {n}{', table moved for each channel' if o else ''}"] = lambda a, n=n, o=o: np.rint(a + off + (lambda t: np.stack([t, np.roll(t, 1, 0), np.roll(t, 1, 1)], 2) if o else t[..., None])(np.tile(bayer(n), (128 // n, 1024 // n)) - .5))
C.update({"random noise, one for all channels": lambda a: np.rint(a + off + rng.random((128, 1024, 1)) - .5), "random noise, three separate": lambda a: np.rint(a + off + rng.random(a.shape) - .5), "Blender 2.7 render dithering": lambda a: blender(a + off),
    "none, rounded (16 to 8 bit)": lambda a: np.rint(a + off), "none, cut off (16 to 8 bit)": lambda a: np.floor(a + off), "none, through YCbCr": lambda a: ycc(np.rint(a + off)), "none, grey table for each channel (profile)": lambda a: profile(np.repeat(a[..., :1], 3, 2) + off, rng),
    "difference of rows, clipped": lambda a: (np.diff(a + gf(rng.normal(size=a.shape), (0, .8, 0)), axis=0, prepend=0) > 0) * 1.})
def st(q):
    lo, hi = q.min(2, keepdims=True), q.max(2, keepdims=True); mid = q.sum(2, keepdims=True) - lo - hi; r = (hi - lo) + (hi == lo); S = states(np.rint((q - lo) / r * 2)); u = states(((q > lo) & (hi > lo)).astype(int)); return np.where(((mid == lo) | (mid == hi))[..., 0], u, -2)
REF = (p1(H0), p2(H0), p5(H0)); print("BREADTH", np.round(REF[0], 2).tolist(), np.round(REF[1], 2).tolist(), np.round(REF[2], 2).tolist(), "\ncandidate | pictures meeting P1, P2, P5, all of P1 to P5 | nearest by P1: distance, numbers P1, P2, P5, picture")
for nm, f in C.items():
    n = np.zeros(4, int); best = (9,)
    for pn, a, A in FAM:
        S = st(f(a)); bad = float((S == -2).mean()); H = spoil(S, rng)
        if bad > .05 or (H >= 0).sum() < 1000: continue
        a1, b, z = p1(H), p2(H), p5(H); d = max(abs(x - y) for x, y in zip(a1, REF[0])); m = [d < .08, all(.75 < x / y < 1.25 for x, y in zip(b, REF[1])), all(.5 < (x + 1e-9) / y < 2 for x, y in zip(z, REF[2]))]; n[:3] += m
        if all(m) and max(p3(H).values()) < 5: n[3] += 1
        if d < best[0]: best = (d, np.round(a1, 2).tolist(), np.round(b, 2).tolist(), np.round(z, 2).tolist(), pn)
    print(nm, "|", n.tolist(), "|", round(best[0], 3), *best[1:], flush=True)
