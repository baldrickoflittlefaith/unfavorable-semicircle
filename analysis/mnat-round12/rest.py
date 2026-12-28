"""What kind of thing is the rest of UPRIGHT? python -B rest.py RAR WORK ; marks: CHECKS.txt, test 1d."""
import sys, pickle; from lib import *; import upright as U; W = U.W; u = np.load(W + "/upright2.npz"); e = u["e"]
# (ii)
for c, f in U.FS.items():
    F = frames(f)[U.ix].astype("f4"); s = u[c + "_s"]; M = apply(F, s); Q = u[c + "_Q"][2]; R = np.array([(m - np.polyval(np.polyfit(Q.ravel(), m.ravel(), 1), Q))[4:-4, 4:-4].ravel() for m in M]); R -= R.mean(1)[:, None]; R /= np.linalg.norm(R, axis=1)[:, None]; C = R @ R.T
    pos = s % 1; dd = np.abs(pos[:, None] - pos[None]); dd = np.minimum(dd, 1 - dd).max(2); wh = np.abs(s[:, None] - s[None]).max(2); t = np.abs(U.ix[:, None] - U.ix[None]) >= 60; iu = np.triu(np.ones_like(t), 1) & t
    a, b = C[iu & (dd <= .15)], C[iu & (dd >= .35)]; near = C[np.triu(np.ones_like(t), 1) & (np.abs(U.ix[:, None] - U.ix[None]) == 2)]
    print(f"{c}: remainders of frames 60 or more apart: same part of a pixel {np.median(a):.3f} ({len(a)} pairs), half a pixel off {np.median(b):.3f} ({len(b)}); by distance of the parts", [(round(x, 2), round(float(np.median(C[iu & (abs(dd - x) < .13)])), 3)) for x in (0, .25, .5)], f"; neighbours in time {np.median(near):.3f}")
    print("   slides in time (down, across), every 8th:", [tuple(np.round(q, 2).tolist()) for q in s[::8]], flush=True)
# (iii)
R = u["WebM_R"]; T = np.zeros((39, 39)); N = np.zeros((39, 39)); [(T.__setitem__((i % 39, j % 39), T[i % 39, j % 39] + R[i, j]), N.__setitem__((i % 39, j % 39), N[i % 39, j % 39] + 1)) for i in range(50) for j in range(50)]; T /= N
p = u["WebM_p"]; ways = {f"{'mirrored, ' if m else ''}turned {90 * k}": (lambda a, k=k, m=m: np.rot90(a[:, ::-1] if m else a, k)) for m in (0, 1) for k in range(4)}
q = np.linspace(0, 100, 40); B = np.array([[max(0, min(j + 1, q[i + 1]) - max(j, q[i])) for j in range(100)] for i in range(39)]); B /= B.sum(1)[:, None]
def best(T):
    o = []
    for n, f in ways.items():
        t = lay(f(e), (p[0], p[1], 0, p[3], p[4]), n=50)[:39, :39] if n == "turned 0" else B @ f(e) @ B.T; t = t - t.mean(); r = np.fft.irfft2(np.fft.rfft2(T - T.mean()) * np.conj(np.fft.rfft2(t)), (39, 39)) / np.linalg.norm(t) / np.linalg.norm(T - T.mean())
        if n == "turned 0": g = np.minimum(np.arange(39), 39 - np.arange(39)); r[np.maximum(g[:, None], g[None]) <= 4] = -1
        i = np.unravel_index(r.argmax(), r.shape); o.append((float(r[i]), n, tuple(int(x) for x in i)))
    return max(o), sorted(o, reverse=True)[:3]
rng = np.random.default_rng(3); nul = []
for _ in range(40): o = rng.permutation(9); nul.append(best(np.concatenate([np.concatenate([T[o[3 * a + b] // 3 * 13:o[3 * a + b] // 3 * 13 + 13, o[3 * a + b] % 3 * 13:o[3 * a + b] % 3 * 13 + 13] for b in range(3)], 1) for a in range(3)], 0))[0][0])
print("second copy of DELOCK in the rest:", best(T)[1], "| exchanged pieces: highest %.3f, middle %.3f" % (max(nul), np.median(nul))); np.save(W + "/rest_tile.npy", T)
