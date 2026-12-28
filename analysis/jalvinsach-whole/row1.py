"6: the first row of JALVINSACH.   PY -B analysis/jalvinsach-whole/row1.py > .../row1.txt"
import sys, glob; sys.path.insert(0, "analysis/jalvinsach-whole")
from common import *
from scipy.ndimage import uniform_filter1d as uf
from scipy.fft import rfft, irfft
g = np.random.default_rng(31); r = J[0].astype(np.float32); b = (r[900:].mean(1) > 128).astype(int); print("end of the row, black 0 white 1:", "".join(map(str, b)))
def place(h):
    T = np.tile(h, 2); q = [(np.mean(T[k:k + 100] == b), k, d) for d, T in (("as it is", T), ("backwards", T[::-1])) for k in range(700)]; return max([(max(a, 1 - a), k + 1, d, "swapped" if a < .5 else "") for a, k, d in q])
t = place(H); c = [place(runs_shuffled(H, g))[0] for _ in range(1000)]; print("(i) best place of the end in H:", t, "; 1,000 shuffled H reach it:", sum(x >= t[0] for x in c), ", highest %.2f" % max(c))
hp = lambda a: a - uf(a, 60, axis=0, mode="nearest")
q = r[:900]; V = [q] + [np.concatenate([q[i * 50:i * 50 + 50] for i in g.permutation(18)]) for _ in range(5)]; SC = (1, .5, .7, 1 / .7, 2)
def res(a, f): n = round(len(a) * f); x = (np.arange(n) + .5) / f - .5; return np.stack([np.interp(x, np.arange(len(a)), uf(a[:, i], max(1, round(1 / f)), mode="nearest")) for i in range(3)], 1).astype(np.float32)
D = {}
Z = np.load("analysis/shared-sources/set.npz")
for k in Z.files:
    if k.startswith("JALV"): continue
    a = np.where(Z[k] < 0, 0, Z[k]).astype(np.float32); D[k + ", rows"] = a.reshape(-1, 3); D[k + ", columns"] = a.transpose(1, 0, 2).reshape(-1, 3)
for f in glob.glob("viewer/composites/**/*.rgb", recursive=True):
    if "jalvinsach" in f: continue
    c = np.fromfile(f, np.uint8); c = c[:len(c) // 3 * 3].reshape(-1, 3).astype(np.float32); c = HV.reshape(-1, 3).astype(np.float32) if "harvest" in f else c; D[f.split("composites/")[1]] = c if len(c) > 2000 else np.pad(c, ((0, 2000), (0, 0)))
D["JALVINSACH, all other rows"] = J[1:].reshape(-1, 3).astype(np.float32)
N = 1 << 17; Q = []
for f in SC:
    for part, (a, e) in (("all", (0, 900)), ("1-300", (0, 300)), ("301-600", (300, 600)), ("601-900", (600, 900))):
        for rev in (1, -1):
            for i, v in enumerate(V): w = hp(res(v[a:e], f))[::rev]; w = w - w.mean(0); Q.append((f, part, rev, i, len(w), np.conj(rfft((w / np.linalg.norm(w)).T.copy(), N)).astype(np.complex64)))
n1 = sorted({x[4] for x in Q}); best = {}
O1 = {n: np.conj(rfft(np.ones(n, np.float32) , N)) for n in n1}
for nm, c in D.items():
    d = hp(c)
    for s in range(0, len(d), N - 2000):
        x = d[s:s + N]; 
        if len(x) < 200 or not x.any(): continue
        F = rfft(x.T.copy(), N); P = rfft((x * x).sum(1), N); en = {n: np.sqrt(np.maximum(irfft(P * O1[n], N), n * 75.)) for n in n1}
        for (f, part, rev, i, n, C) in Q:
            y = irfft((F * C).sum(0), N)[:N - 2000] / en[n][:N - 2000]; m = int(y.argmax()); key = (part, min(i, 1)); v = (float(y[m]), nm, round(f, 2), rev, s + m)
            best.setdefault(key, []).append(v)
print("(ii) best likeness of pixels 1 to 900 and of thirds; sources", len(D))
for part in ("all", "1-300", "301-600", "601-900"): a, b_ = sorted(best[part, 0], reverse=True), sorted(best[part, 1], reverse=True); print(f"   {part}: ", a[:4], f"| 5 reordered versions at most {b_[0][0]:.2f} in {b_[0][1]}")
