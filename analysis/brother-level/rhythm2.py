"""Step 4c, later addition 1: second measure, corner square, sum of all.   -> rhythm2.txt, rhythm2.npz"""
import rhythm as r1
from rhythm import *
log2 = open(OUT + "rhythm2.txt", "w")
def say(*a): print(*a); print(*a, file=log2, flush=True)
Z = abs(F - 0.2929) <= 0.002
def dens(p):
    out = []
    for pp in (p, p[::-1]):
        k = np.full(1100, np.nan); t = max(30, 0); l = pp > t
        for u in range(-358, 359):
            s = (U == u) & (abs(V) <= 361); k[u + 550] = np.log(l[s].mean() + .02)
        out.append(k)
    return out
def total(p): return [spec(k) for k in q(p)] + [spec(k) for k in dens(p)]
def info(x, z=Z): return f"highest {F[x.argmax()]:.4f} ({x.max():.2f}); at 0.2929 {x[z].max():.2f}, share of others as high {(x[~z] >= x[z].max()).mean():.4f}"
def mark(a, b): sh = [(x[~Z] >= x[Z].max()).mean() for x in (a, b)]; return min(sh) == 0 and max(sh) <= .01
def summ(t): x = sum(y**2 for y in t); return x[Z].max() >= x[~Z].max()
if __name__ == "__main__":
    t = total(g); np.savez(OUT + "rhythm2.npz", F=F, t=np.array(t))
    for n, x in zip(("likeness, u", "likeness, v", "lit share, u", "lit share, v"), t): say(f"BROTHER, {n}: {info(x)}")
    say("second measure, mark met:", mark(t[2], t[3])); say(f"sum of all four: {info(sum(y**2 for y in t))}; mark met: {summ(t)}")
    # corner square alone, moved to the middle
    p = np.roll(g, (256, 256), (0, 1)); far = (abs(U) > 148) | (abs(V) > 148); z4 = abs(F - .2929) <= .004
    for n, pp in (("corner copy", p), ("middle copy", g)):
        o = []
        for m in (pp, pp[::-1]):
            k = np.full(1100, np.nan); right, up = np.full_like(m, np.nan), np.full_like(m, np.nan); right[:, :-1] = m[:, 1:]; up[1:] = m[:-1]; mm = (right + up) / 2
            for u in range(-147, 147):
                s = (U == u) & (abs(V) <= 147) & ~np.isnan(mm); x, y = m[s], mm[s]
                if x.std() > 3 and y.std() > 3: k[u + 550] = np.corrcoef(x, y)[0, 1]
            o.append(spec(k))
        say(f"{n}: u {info(o[0], z4)} | v {info(o[1], z4)}")
    z = np.load("analysis/shared-sources/set.npz", allow_pickle=True); src = []
    for n in z.files:
        a = z[n]
        if n.upper().startswith("BROTHER") or a.ndim < 2 or min(a.shape[:2]) < 200: continue
        a = (a.max(2) if a.ndim == 3 else a).astype(np.float32)
        if a.std() >= 5: src.append(np.asarray(Image.fromarray(a).resize((512, 512), Image.NEAREST) if min(a.shape) < 512 else Image.fromarray(a[:512, :512])))
    def outline(p): m = np.minimum.reduce([p, np.roll(p, 1, 0), np.roll(p, -1, 0), np.roll(p, 1, 1), np.roll(p, -1, 1)]); return np.clip((p - m) * 2, 0, 255)
    for nm, how in (("not turned", None), ("nearest", Image.NEAREST), ("bilinear", Image.BILINEAR), ("bicubic", Image.BICUBIC)):
        T = [total(outline(np.asarray(Image.fromarray(p).rotate(45, how)) if how is not None else p)) for p in src]
        say(f"control, {nm}, outlined: second measure met by {sum(mark(t[2], t[3]) for t in T)}, sum highest at 0.2929 in {sum(summ(t) for t in T)} of {len(T)}")
