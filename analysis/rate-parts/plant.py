"""The planted control of test 1a.   python -B plant.py FOLDER BOUND > plant.txt     8 pieces of RATE x 10 soundtracks, one speed and direction each, at equal loudness and 6 dB under; Vorbis; found with the same program and bound."""
import sys; from scan import *; import subprocess, scipy.signal as ss
W = Path(sys.argv[1]); BOUND = float(sys.argv[2]); T = {k: v for k, v in templates().items() if not k.startswith("false")}; M = Det(T); M.least = .1; rg = np.random.default_rng(5); C = [l for l in SD if 120 <= float(l[1]) <= 3000 and "RATE" not in l[4]]; res = {}; n = 0
for i in rg.permutation(len(C)):
    if n == 10: break
    l = C[i]; x = z.ff(["-t", "300", "-i", str(P / l[4]), "-map", "0:a:0", "-ar", str(SR)], int(l[2]))[0]
    if (np.abs(x) > 1e-3).mean() < .5: continue
    n += 1
    for lev, g in (("equal", 1.), ("6 dB under", .5)):
        for k0 in range(0, 8, 4):                 # four pieces in one copy, in quarters of the time
            y = x.copy(); put = []
            for q, k in enumerate(list(T)[k0:k0 + 4]):
                r2 = np.random.default_rng([n, k0 + q]); sp = float(2 ** r2.uniform(-2, 2)); bk = bool(r2.integers(2)); p = ss.resample(T[k], int(len(T[k]) / sp)); p = p[::-1] if bk else p; w = len(y) // 4; m = min(len(p), w - SR); a = q * w + int(r2.integers(0, max(1, w - m - SR // 2))); h = y[a:a + m]; p = p[:m]; y[a:a + m] += (p / (p.std() + 1e-9) * max(h.std(), 1e-3) * g).astype("f4"); put.append((k, sp, bk, a / SR))
            y = y / max(1, np.abs(y).max()); fn = str(W / "plant.ogg"); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libvorbis", "-b:a", "96k", fn], input=y.astype("<f4").tobytes()); v = z.ff(["-i", fn, "-ar", str(SR)])[0]; r, _ = M.look(np.pad(v, (4410, 0)).astype("f4"), False)
            for k, sp, bk, a in put:
                c = [e for e in r if e[0] == k and abs(e[2] - .1 - a) < max(.5, 2 / sp) and abs(e[4] / sp - 1) < .025 and bool(e[6]) == bk]; val = max([e[1] for e in c], default=0); res.setdefault((lev, "speed under 1" if sp < 1 else "speed over 1"), []).append(val)
    print(n, l[4].split("/")[-1][:40], flush=True)
for k, v in sorted(res.items()): print(*k, ": %d of %d found above %.3f; middle value %.2f" % (sum(q > BOUND for q in v), len(v), BOUND, np.median(v)))
