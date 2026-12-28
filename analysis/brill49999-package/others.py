"""Every noise of season 15 against the whole right channel of BRILL 49999 at three clocks, forwards and backwards.   usage: others.py NOISE.pkl   (B49999 = WORK, W=10, whole.py run before)"""
import sys, pickle, numpy as np
noise = sys.argv[1]; import os; W0 = os.environ["B49999"]; sys.dont_write_bytecode = True; sys.path.insert(0, "analysis/brill49999-package"); sys.argv = ["x", noise, W0, "-"]
import waves as Q
from chain import *
a = np.memmap(S + "a.f32", "<f4").reshape(-1, 2)[:, 1]; est.x = np.array(a, float); X = feats(623); K = np.array(list(KNOWN)); A = X.reshape(623, 68, -1)[40:580][:, K].reshape(-1, X.shape[1]); y = np.tile([KNOWN[c] for c in K], 540); A = np.c_[A, np.ones(len(A))]; G = A.T @ A; m = len(G) - 1; G[:m, :m] += np.eye(m) * len(A) * 9e-6; w = np.linalg.solve(G, A.T @ y)
def read(clock):
    o = []; N = int(len(a) / sr * clock) - 100
    for k in range(60, N, 40000): o.append(taps(np.arange(k, min(k + 40000, N)) * 2400 / clock + (F0 % 1 if clock == 2400 else 0))[:, H - W:H + W + 1] @ w[:-1] + w[-1])
    return np.concatenate(o).astype("f8")
d = pickle.load(open(noise, "rb")); todo = [(k, r) for k, r in d.items() if 15 in r["seasons"]]; L = 4800
for clock in (2400, 2500, 5000):
    s = Q.flat(np.clip(read(clock), -60, 320)); N = next_fast_len(len(s) + L); F = rfft(s, N); c1 = np.r_[0, np.cumsum(s)]; c2 = np.r_[0, np.cumsum(s * s)]; nrm = np.sqrt(np.maximum(c2[L:] - c2[:-L] - (c1[L:] - c1[:-L]) ** 2 / L, 1)); floor = np.percentile(nrm, 5)
    for name, rec in todo:
        key = next((k for k in Q.FMT if name.startswith(k)), None); fmt, ch = Q.FMT[key] if key else ("u8", 1); x = np.asarray(rec["a"], float)[1600:]; x = x.reshape(-1) if ch == 2 else x.reshape(len(x), -1)[:, 0]; c, st = Q.tobytes(x, fmt)
        if st == 2: c = np.repeat(c, 2)                                     # only every second byte is known; its neighbour is filled with the same value
        for back in (0, 1):
            q = Q.flat(c[::-1] if back else c); g = []; z = []
            for k in range(0, len(q) - L + 1, L * 4):
                t = q[k:k + L] - q[k:k + L].mean()
                if t.std() < 2: continue
                r = irfft(F * np.conj(rfft(t, N)), N)[:len(s) - L + 1] / np.maximum(nrm, floor) / np.sqrt(t @ t); j = int(r.argmax()); g.append(j - k); z.append(r[j] / r.std())
            if not g: continue
            g = np.array(g); n = np.array([(abs(g - u) <= 3).sum() for u in g]); i = int(n.argmax()); at = (g[i] + 60) / clock; print(f"{clock} {name[:8]} {fmt} {'backwards' if back else 'forwards '} {len(g)} blocks, {n[i]} on one line{' (start %d:%06.3f)' % (at // 60, at % 60) if n[i] > 1 else ''}, best score {max(z):.1f} sd {'FOUND' if n[i] >= 4 and n[i] * 2 >= len(g) else ''}", flush=True)
