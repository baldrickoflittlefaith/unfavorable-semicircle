"""From which moment of DELOCK is the speckle of UPRIGHT? python -B moments.py RAR WORK ; marks: CHECKS.txt, test 2. Place and filter come from the bars (upright.py), no window may slide."""
import sys; from lib import *; from upright import FS, ix, first, D, d, W
z = np.load(W + "/upright.npz"); p, h = z["WebM_p"], z["h"]; rng = np.random.default_rng(12); L = 90
Tn = lambda a: (taps(a, p) @ h).reshape(50, 50)                                                       # laid under UPRIGHT and passed through the filter
sec = np.array([D[i:i + 30].mean(0) for i in range(0, 5190 - 30, 30)]); N = len(sec) - 2; win = np.array([sec[i:i + 3].mean(0) for i in range(N)]); V = np.array([Tn(a - d) for a in win])
bar = edt(~np.tile(D.max(0) * 0 + d > 100, (3, 3)))[100:200, 100:200]; near = lay((bar < 4).astype(float), p); keep = near < .05; print(f"{N} windows of 3 seconds; bars = average above 100 ({(d > 100).mean():.3f} of DELOCK); pixels away from the bars: {keep.sum()} of 2500")
Y, X = np.mgrid[:50, :50]; blk = (Y % 39) // 5 * 8 + (X % 39) // 5
def score(R, m, VV=V): r = R[m] - R[m].mean(); v = VV[:, m]; v = v - v.mean(1)[:, None]; return v @ r / np.linalg.norm(r) / np.maximum(np.linalg.norm(v, axis=1), 1e-9)
def beats(R, m, a, b, n=2000):
    ids = np.unique(blk[m]); w = 0; bl = blk[m]; r = R[m]; va, vb = V[a][m], V[b][m]; G = [np.where(bl == i)[0] for i in ids]
    for _ in range(n): k = np.concatenate([G[i] for i in rng.integers(0, len(ids), len(ids))]); w += co(r[k], va[k]) > co(r[k], vb[k])
    return w / n
def place_of(s, k): o = [i for i in np.argsort(-s) if abs(i - k) > 2]; return 1 + int((s[o] > s[max(0, k - 2):k + 3].max()).sum())
for m, nm in ((keep, "(a) away from the bars"), (np.ones((50, 50), bool), "(b) all pixels")):
    print(nm)
    for c in ("WebM", "MP4"):
        for k, R in (("first half", z[c + "_hr"][0]), ("second half", z[c + "_hr"][1]), ("all", z[c + "_R"])):
            s = score(R, m); o = np.argsort(-s)[:5]; print(f"   {c} {k}: best {[(int(i), round(float(s[i]), 3)) for i in o]} | seconds 0-2: {s[0]:.3f} (place {(s > s[0]).sum() + 1}) | 53-55: {s[53]:.3f} (place {(s > s[53]).sum() + 1}) | 38-40: {s[38]:.3f} (place {(s > s[38]).sum() + 1}) | middle {np.median(s):.3f}; 0-2 beats 53-55 in {beats(R, m, 0, 53):.3f} of draws", flush=True)
s = score(z["WebM_R"], keep); w = int(s.argmax()); print("other ways up, best of all windows:", {q: round(max(co(z["WebM_R"][keep], Tn(f(a - d))[keep]) for a in win[::3]), 3) for q, f in {"turned 90": lambda a: np.rot90(a), "turned 180": lambda a: np.rot90(a, 2), "turned 270": lambda a: np.rot90(a, 3), "mirrored": lambda a: a[:, ::-1], "mirrored 90": lambda a: np.rot90(a[:, ::-1]), "mirrored 180": lambda a: a[::-1], "mirrored 270": lambda a: np.rot90(a[:, ::-1], 3)}.items()})
print("how alike are the windows to each other (filtered, away from the bars): 0-2 with 53-55 %.3f; middle of all pairs %.3f" % (co(V[0][keep], V[53][keep]), np.median(np.corrcoef(V[:, keep]))))
# plants: strength of the window's part = the share the best window reaches
R = z["WebM_R"]; a = max(s[w], .05)
def slidR(): i, j = rng.integers(4, 35, 2); t = np.zeros((39, 39)); t[:] = R[:39, :39]; t = np.roll(t, (i, j), (0, 1)); return np.tile(t, (2, 2))[:50, :50]
for lab, ws in (("0-2", [0] * 20), ("53-55", [53] * 20), ("random", list(rng.integers(0, N, 20)))):
    ok = [];
    for q in ws: v = V[q] / V[q][keep].std() * R[keep].std(); Q = a * v + (1 - a * a) ** .5 * slidR(); u = score(Q, keep); ok.append(abs(int(u.argmax()) - q) <= 2)
    print(f"plants {lab}, strength {a:.3f}: right window named {sum(ok)} of 20")
for a2 in (.3, .4, .5, .6): print(f"   random windows, strength {a2}: {sum(abs(int(score(a2 * V[q] / V[q][keep].std() * R[keep].std() + (1 - a2 ** 2) ** .5 * slidR(), keep).argmax()) - q) <= 2 for q in rng.integers(0, N, 60))} of 60")
