import sys, numpy as np; sys.argv = [sys.argv[0], sys.argv[1]]
import importlib.util, os
sp = importlib.util.spec_from_file_location("precision", os.path.join(os.path.dirname(os.path.abspath(__file__)), "precision.py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
S = sys.argv[1]; key, fwd, inv, sets, Image = m.key, m.fwd, m.inv, m.sets, m.Image
G = np.asarray(Image.open(m.D + "june_22_GOLDEN_version.png").convert("RGB")).reshape(-1, 3); V = np.load(S + "/golden.npy").astype(float); C = inv(V[:, 0], V[:, 1], V[:, 2], .299, .114, 0)
rng = np.random.default_rng(1)
print("(i) GOLDEN, lit pixels with no channel under 6 or over 249")
for n, X in (("as posted", G), ("CONTROL read off the video", C)):
    q = X[(X.mean(1) > 40) & (X.min(1) >= 6) & (X.max(1) <= 249)]; sh = np.clip(q.astype(int) + rng.integers(-3, 4, q.shape), 0, 255).astype(np.uint8)
    print(f"  {n}: {len(q)} pixels, different colours {len(np.unique(key(q)))}; a video could give", {k: round(float(s[key(q)].mean()), 3) for k, s in sets.items()}, " nudged", {k: round(float(s[key(sh)].mean()), 3) for k, s in sets.items()})
P = np.asarray(Image.open(m.D + "june_22_LOCK_version.png").convert("RGB")).reshape(-1, 3); i = np.floor(np.arange(49342) * 19 / 15 + .35).astype(int); un = np.setdiff1d(np.arange(62500), i); L = np.load(S + "/lock.npy").astype(float)
base = inv(L[:, 0], L[:, 1], L[:, 2], .299, .114, 0).astype(int)
def nudged():   # a random colour that turns back into the same Y, U, V
    out = base.copy(); todo = np.arange(len(base))
    for _ in range(60):
        c = np.clip(base[todo] + rng.integers(-2, 3, (len(todo), 3)), 0, 255); ok = (np.abs(fwd(c) - L[todo]) <= [.51, .92, .94]).all(1); out[todo[ok]] = c[ok]; todo = todo[~ok]
    return out, len(todo)
def rough(x): h = np.bincount(x, minlength=256)[41:250].astype(float); return (np.diff(h, 2) ** 2).sum() / h.sum()
P = P.astype(int)
print("\n(ii) LOCK, unevenness of the level counts, 41 to 249")
N = [nudged() for _ in range(200)]; print("  colours that found no nudge", N[0][1])
sn = np.array([[rough(x[:, c]) for c in range(3)] for x, _ in N])
for c in range(3): print("  channel", "RGB"[c], "posted", round(rough(P[i][:, c]), 3), " nudged forgeries: middle", round(np.median(sn[:, c]), 3), "range", sn[:, c].min().round(3), sn[:, c].max().round(3), " read off video", round(rough(base[:, c]), 3), " posted, unseen", round(rough(P[un][:, c]), 3))
for c in range(3):
    h = np.bincount(P[i][:, c], minlength=256); hu = np.bincount(P[un][:, c], minlength=256); hn = np.mean([np.bincount(x[:, c], minlength=256) for x, _ in N[:50]], 0)
    print("  channel", "RGB"[c], "levels never used: posted shown", int((h == 0).sum()), "unseen", int((hu == 0).sum()), " | counts at levels 100-119 posted", h[100:120].tolist(), "nudged", hn[100:120].round().astype(int).tolist(), "| 0-7", h[:8].tolist(), hn[:8].round().astype(int).tolist(), "| 255:", h[255], round(hn[255]))
g = lambda x: (x.max(1) == x.min(1)).mean()
print("  exact greys, lit: posted shown", round(g(P[i][P[i].mean(1) > 40]), 4), "unseen", round(g(P[un][P[un].mean(1) > 40]), 4), "nudged", round(g(N[0][0][base.mean(1) > 40]), 4)); print("  dark pixels: posted commonest", [(k, int(v)) for k, v in zip(*[a[np.argsort(-np.unique(key(P[i]), return_counts=True)[1])[:8]] for a in np.unique(key(P[i]), return_counts=True)])], " nudged different colours", len(np.unique(key(N[0][0]))), "posted", len(np.unique(key(P[i]))))
np.save(S + "/nudged.npy", N[0][0].astype(np.uint8))
