"Candidate (a): DUAL.   PY -B analysis/golden-strip/dual.py > analysis/golden-strip/dual.txt"
import sys; sys.path.insert(0, "analysis/golden-strip")
from lib import *
L = lit(golden())[676:768, :384]; rng = np.random.default_rng(1)
d = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)]); N = 769*769; D = d[np.minimum(np.arange(N)*2+1, len(d)-1)].reshape(769, 769, 3)/128.-1
Q = lambda D: np.concatenate([D, D**2, D[..., :1]*D[..., 1:2], D[..., 1:2]*D[..., 2:], D[..., :1]*D[..., 2:], D[..., :1]*0+1], 2).astype(np.float32)
F0 = Q(D); blocks = rng.permutation(48); SH = np.concatenate([np.arange(b*16, b*16+16) for b in blocks] + [[768]]); F1 = F0[SH]
half = {"columns": (np.arange(384) < 192)[None].repeat(46, 0), "rows": (np.arange(46) < 23)[:, None].repeat(384, 1)}
def run(F, w, y0):
    "best offset on one part, judged on the other: likeness of foretold and true density"
    T = dens(w); rows = np.arange(46)*2+y0+676; out = {k: [] for k in half}
    for flip in (0, 1):
        for dx in (-8, 0, 8):
            c = np.clip((768-np.arange(384) if flip else np.arange(384))+dx, 0, 768)
            for dy in range(-768, 769):
                r = rows+dy; ok = (r >= 0) & (r < 769)
                if ok.sum() < 40: continue
                X = F[r[ok]][:, c]; Y = T[ok]
                for k, h in half.items():
                    for s in (0, 1):
                        a = (h if s else ~h)[ok]; b = ~a; A = X[a]; co = np.linalg.solve(A.T@A+.5*np.eye(10), A.T@Y[a]); out[k].append((cor(A@co, Y[a]), cor(X[b]@co, Y[b]), dy, flip, dx, s))
    return out
for nm, w, y0 in (("even", L[::2], 0), ("odd", L[1::2], 1)):
    for src, F in (("DUAL", F0), ("control, blocks shuffled", F1)):
        o = run(F, w, y0)
        for k in o:
            for s in (0, 1):
                v = [q for q in o[k] if q[5] == s]; b = max(v); mv = {q[2]-b[2]: round(q[1], 2) for q in v if q[3:5] == b[3:5] and q[2]-b[2] in (-10, -1, 1, 10)}; z = [q for q in v if q[2:5] == (0, 0, 0)]
                print(f"{nm} set | {src} | by {k}, part {s}: chosen {b[0]:.3f}, held-out {b[1]:.3f} at row {b[2]}, flip {b[3]}, column {b[4]}; moved {mv}; in place held-out {z[0][1]:.3f}", flush=True)
from scipy.ndimage import gaussian_filter1d
R = gaussian_filter1d(np.concatenate([D[:, :384], D[:, ::-1][:, :384]]), 4, axis=1); zz = lambda a: (a-a.mean(-1, keepdims=True))/(a.std(-1, keepdims=True)+1e-6)
R = R.transpose(2, 0, 1).reshape(-1, 384); R = np.concatenate([R, -R])
for nm, w in (("even", L[::2]), ("odd", L[1::2])):
    for cn, v in (("strip rows", w), ("control, strip rows reversed", w[:, ::-1])):
        T = gaussian_filter1d(v, 4, axis=1)
        for s in (0, 1):
            a = slice(0, 192) if s else slice(192, 384); b = slice(192, 384) if s else slice(0, 192); S = zz(T[:, a])@zz(R[:, a]).T/192; H = zz(T[:, b])@zz(R[:, b]).T/192; i = S.argmax(1); q = i % 1538
            print(f"{nm} rows one by one | {cn}, part {s}: chosen {S.max(1).mean():.3f}, held-out {H[np.arange(46), i].mean():.3f}; DUAL rows chosen follow the strip's order: {np.corrcoef(np.arange(46), q % 769)[0,1]:.2f}")
