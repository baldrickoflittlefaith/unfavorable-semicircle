"""rows_plants.py WORK: control of test A3. Planted pictures played as bytes.   python -B rows_plants.py WORK > rows_plants.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, subprocess, pathlib, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan18 as s, ring18 as g
from PIL import Image
rng = np.random.default_rng(183); o = g.photos(); W = pathlib.Path(sys.argv[1]); W.mkdir(parents=True, exist_ok=True); ok = 0
for i in range(40):
    w = int(rng.choice([64, 128, 256, 512])); b = int(rng.choice([1, 3, 4])); rate = float(np.exp(rng.uniform(np.log(1500), np.log(44100)))); need = int(16 * rate); h = need // (w * b) + 1; a = o[rng.integers(len(o))]; q = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((w, w * a.shape[0] // a.shape[1]))).astype(float); q = np.concatenate([q[::(-1) ** k] for k in range(h // len(q) + 1)])[:h]
    v = q.mean(2) if b == 1 else q if b == 3 else np.concatenate([q, np.full(q.shape[:2] + (1,), 255.)], 2); y = ((v.ravel() - 128) / 128)[:need]; x = np.interp(np.arange(16 * s.R) * rate / s.R, np.arange(len(y)), y).astype("<f4"); f = W / ("r%d.m4a" % i); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(s.R), "-ac", "2", "-i", "-", "-c:a", "aac", "-b:a", "128k", str(f)], input=np.stack([x, x], 1).tobytes()); L = w * b * s.R / rate; r = []
    for t, X in s.stream(f):
        z = s.rows_test((X[:, 0] * 128).astype("f4"))
        if z and z[1] - z[2] >= .05 and z[1] - z[3] >= .15: r.append(z[0])
    hit = len(r) >= 3 and any(abs(p - u) <= max(1, p / 2000) and abs(p - v) <= max(1, p / 2000) for p, u, v in zip(r, r[1:], r[2:])); ok += hit; print("%3d pixels of %d bytes at %6.0f a second, a row lasts %7.1f samples: %s%s" % (w, b, rate, L, "candidate" if hit else "not found", "" if 64 <= L <= 20000 else " (outside the range searched)"))
print("planted pictures that become candidates: %d of 40" % ok)
