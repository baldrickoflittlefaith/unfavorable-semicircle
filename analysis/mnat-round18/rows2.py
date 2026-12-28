"""rows2.py plants WORK | rows2.py scan OUTDIR k n: second version of test A3. Marks in CHECKS.txt."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, subprocess, pathlib, numpy as np, scipy.fft as sf; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan18 as s
from scipy.ndimage import uniform_filter1d
N, M = s.N, s.MAXL
def test(x):
    o = []
    for w, lo, hi in ((1250, 64, 1250), (5000, 1250, 5000), (20000, 5000, 20000)):
        y = x - uniform_filter1d(x, w, mode="nearest")
        if y.std() < .2: o.append(None); continue
        F = sf.rfft(y, 1 << 18); a = sf.irfft(F.real ** 2 + F.imag ** 2, 1 << 18)[:M + 1]; c = np.concatenate([[0], np.cumsum(y.astype("f8") ** 2)]); k = np.arange(M + 1); r = a / np.sqrt(c[N - k] * (c[N] - c[k]) + 1e-9); z = np.flatnonzero(r[:hi] < 0)
        if not len(z): o.append(None); continue
        b = r[:hi + 1].copy(); b[:max(lo, z[0])] = -1; i = int(b.argmax()); m = min(8, M // i); q = float(r[max(0, m * i - 8):m * i + 9].max()); r2 = float(r[2 * i - 2:2 * i + 3].max()); o.append((i, float(r[i]), r2, q) if r[i] >= .35 and r[i] - r2 >= .02 and r[i] - q >= .05 else None)
    return o
same = lambda a, b: a is not None and b is not None and abs(a[0] - b[0]) <= max(1, a[0] / 2000)
def plants(W, seed=184):
    import ring18 as g
    from PIL import Image
    rng = np.random.default_rng(seed); ph = g.photos(); W = pathlib.Path(W); W.mkdir(parents=True, exist_ok=True); ok = n = 0
    while n < 40:
        w = int(rng.choice([64, 128, 256, 512])); b = int(rng.choice([1, 3, 4])); rate = float(np.exp(rng.uniform(np.log(1500), np.log(44100)))); L = w * b * s.R / rate
        if not 64 <= L <= 20000: continue
        n += 1; need = int(16 * rate); h = need // (w * b) + 1; a = ph[rng.integers(len(ph))]; q = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((w, w * a.shape[0] // a.shape[1]))).astype(float); q = np.concatenate([q[::(-1) ** k] for k in range(h // len(q) + 1)])[:h]; v = q.mean(2) if b == 1 else q if b == 3 else np.concatenate([q, np.full(q.shape[:2] + (1,), 255.)], 2); y = ((v.ravel() - 128) / 128)[:need]; x = np.interp(np.arange(16 * s.R) * rate / s.R, np.arange(len(y)), y).astype("<f4"); f = W / "r.m4a"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(s.R), "-ac", "2", "-i", "-", "-c:a", "aac", "-b:a", "128k", str(f)], input=np.stack([x, x], 1).tobytes()); T = [test((X[:, 0] * 128).astype("f4")) for _, X in s.stream(f)]; hit = any(same(T[i][j], T[i + 1][j]) and same(T[i + 1][j], T[i + 2][j]) for i in range(len(T) - 2) for j in range(3)); right = any(same(T[i][j], T[i + 1][j]) and same(T[i + 1][j], T[i + 2][j]) and abs(T[i][j][0] / L - round(T[i][j][0] / L)) < .01 for i in range(len(T) - 2) for j in range(3)); ok += hit; print("%3d pixels of %d bytes at %6.0f a second, a row lasts %7.1f samples: %s%s" % (w, b, rate, L, "candidate" if hit else "not found", ", right distance" if right else ""), flush=True)
    print("planted pictures that become candidates: %d of 40" % ok)
def scan(O, k, n):
    O = pathlib.Path(O); O.mkdir(parents=True, exist_ok=True)
    with open(O / f"rows2-{k}.tsv", "w") as fo:
        for name, f in s.items()[k::n]:
            P = {}
            for t, X in s.stream(f):
                if t > 3600 and (t // 4) % 18 > 2: continue
                for ch in (0,) if np.array_equal(X[:, 0], X[:, 1]) else (0, 1):
                    x = (X[:, ch] * 128).astype("f4"); T = test(x) if x.std() >= .2 else [None] * 3; P[t, ch] = T
                    for j in range(3):
                        a, b = P.get((t - 8, ch)), P.get((t - 4, ch))
                        if a and b and same(a[j], b[j]) and same(b[j], T[j]): fo.write("%s\t%d\t%d\t%d\t%.3f\t%.3f\t%.3f\n" % (name, ch, t - 8, *T[j]))
            fo.flush(); print(name, flush=True)
if __name__ == "__main__":
    plants(sys.argv[2]) if sys.argv[1] == "plants" else scan(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
