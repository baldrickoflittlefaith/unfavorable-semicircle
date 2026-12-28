"""Step 4c: does the picture hold the rhythm that a turn by 45 degrees leaves?   -> rhythm.txt, rhythm.npz"""
from common import *
from scipy.ndimage import uniform_filter1d
log = open(OUT + "rhythm.txt", "w") if __name__ == "__main__" else None
def say(*a): print(*a); print(*a, file=log, flush=True)
F = np.arange(0.02, 0.50001, 0.0005); U, V = C - R, C + R - 511
def q(p, oct=True):
    """Likeness of line u with u + 1 (their pixels lie half a step apart; the mean of the two neighbours is taken), inside the octagon, for both directions."""
    out = []
    for pp in (p, p[::-1]):
        k = np.full(1100, np.nan); a = pp[:-1, :]; right = np.full_like(pp, np.nan); right[:, :-1] = pp[:, 1:]; up = np.full_like(pp, np.nan); up[1:] = pp[:-1]
        m = (right + up) / 2; ok = ~np.isnan(m) & ((abs(U) + 1 <= 361) & (abs(V) + 1 <= 361) if oct else True)
        for u in range(-358, 359):
            s = ok & (U == u); x, y = pp[s], m[s]
            if len(x) > 60 and x.std() > 3 and y.std() > 3: k[u + 550] = np.corrcoef(x, y)[0, 1]
        out.append(k)
    return out
def spec(k):
    i = np.nonzero(~np.isnan(k))[0]; y = k[i]; full = np.interp(np.arange(i[0], i[-1] + 1), i, y); y = (full - uniform_filter1d(full, 9))[i - i[0]]
    y = y / (y.std() + 1e-9); return abs(np.exp(-2j * np.pi * np.outer(F, i)) @ y) / np.sqrt(len(i))
def judge(p, oct=True):
    s = [spec(k) for k in q(p, oct)]; z = abs(F - 0.2929) <= 0.002
    return s, [(float(F[x.argmax()]), float(x.max()), float(x[z].max()), float((x[~z] >= x[z].max()).mean())) for x in s]
def passed(j): r = [x[3] for x in j]; return min(r) == 0 and max(r) <= 0.01
if __name__ == "__main__":
    import zipfile, io
    s, j = judge(g); np.savez(OUT + "rhythm.npz", F=F, u=s[0], v=s[1])
    for n, x in zip(("across upright lines (u)", "across level lines (v)"), j): say(f"BROTHER, {n}: highest peak at {x[0]:.4f} with height {x[1]:.2f}; at 0.2929 height {x[2]:.2f}, share of other frequencies as high {x[3]:.4f}")
    say("mark met:", passed(j)); say("the same frequency highest in both:", abs(j[0][0] - j[1][0]) <= .002)
    for ch in range(3): say(f"  colour channel {ch}:", [tuple(round(v, 4) for v in x) for x in judge(A[..., ch])[1]])
    # controls: pictures of the project, 512 x 512 pieces, turned by this program
    z = np.load("analysis/shared-sources/set.npz", allow_pickle=True); say("control pictures in the file:", len(z.files))
    rng = np.random.default_rng(2); src = []
    for n in z.files:
        a = z[n]
        if n.upper().startswith("BROTHER") or a.ndim < 2 or min(a.shape[:2]) < 200: continue
        a = (a.max(2) if a.ndim == 3 else a).astype(np.float32)
        if a.std() < 5: continue
        src.append((n, np.asarray(Image.fromarray(a).resize((512, 512), Image.NEAREST) if min(a.shape) < 512 else Image.fromarray(a[:512, :512]))))
    say("used:", len(src), [n for n, _ in src])
    def outline(p): m = np.minimum.reduce([p, np.roll(p, 1, 0), np.roll(p, -1, 0), np.roll(p, 1, 1), np.roll(p, -1, 1)]); return np.clip((p - m) * 2, 0, 255)
    for nm, how in (("nearest", Image.NEAREST), ("bilinear", Image.BILINEAR), ("bicubic", Image.BICUBIC)):
        for o in (False, True):
            res = [passed(judge(outline(t) if o else t)[1]) for t in (np.asarray(Image.fromarray(p).rotate(45, how)) for _, p in src)]
            say(f"control, turned by 45 degrees, {nm}{', then outlined' if o else ''}: mark met by {sum(res)} of {len(res)}")
    res = [passed(judge(outline(p))[1]) for _, p in src]; say(f"control, not turned, outlined: mark met by {sum(res)} of {len(res)}")
