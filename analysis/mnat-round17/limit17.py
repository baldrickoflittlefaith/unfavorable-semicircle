"""Test 5 of CHECKS.txt: makes the pairs from LIMIT's own sounds.   PY -B limit17.py make WORK   (needs WORK/webm.f32 and mp4.f32, 44,100 a second, two channels)   then the programs of analysis/limit-copies on every folder WORK/KIND; then   PY -B limit17.py read WORK > limit17.txt"""
import sys, os, re, subprocess, numpy as np; sys.path.insert(0, "../stretching"); W = sys.argv[2]; KINDS = ["real", "paul2048", "paul4096", "phase2048", "phase1024", "oneblock", "bands"]; SR = 44100; LAG = [550, 440, 660, 770, 660, 440]
if sys.argv[1] == "make":
    from make import paul, rubber, codec
    z = np.load(W + "/real/cuts.npz"); rng = np.random.default_rng(1717); out = {k: {} for k in KINDS[1:]}
    def phases(x, step):
        N = 2 * step; w = np.sin(np.pi * (np.arange(N) + .5) / N); x = np.pad(x, N); y = np.zeros(len(x) + N)
        for a in range(0, len(x) - N, step): F = np.fft.rfft(x[a:a + N] * w); y[a:a + N] += np.fft.irfft(np.abs(F) * np.exp(2j * np.pi * rng.random(len(F))), N) * w
        return y[N:len(x) - N]
    def one(x): F = np.fft.rfft(x); return np.fft.irfft(np.abs(F) * np.exp(2j * np.pi * rng.random(len(F))), len(x))
    def vocoder(x):
        N = 2048; F = np.fft.rfftfreq(N, 1 / SR); edges = np.r_[0, 45 * 2 ** (np.arange(0, 28) / 3), SR]; g = np.digitize(F, edges); w = np.hanning(N); y = np.zeros(len(x) + N); n = rng.normal(size=len(x) + N)
        for a in range(0, len(x) - N, N // 2):
            X, Z = np.fft.rfft(x[a:a + N] * w), np.fft.rfft(n[a:a + N]); e = np.sqrt(np.bincount(g, np.abs(X) ** 2, minlength=len(edges) + 1) / (np.bincount(g, np.abs(Z) ** 2, minlength=len(edges) + 1) + 1e-20)); y[a:a + N] += np.fft.irfft(Z * e[g], N) * w
        return y[:len(x)]
    for i in range(6):
        x = z[f"a{i}"][:, 0]; N = len(x); core = x[SR:-SR]; short = rubber(core, 1 / 8, W, True)
        f = {"paul2048": lambda: paul(short, 8., 2048, rng), "paul4096": lambda: paul(short, 8., 4096, rng), "phase2048": lambda: phases(core, 2048), "phase1024": lambda: phases(core, 1024), "oneblock": lambda: one(core), "bands": lambda: vocoder(core)}
        for k, fn in f.items():
            a, b = fn(), fn(); g = .3 / np.abs(a).max(); fit = lambda v, d: np.pad(v, (SR + d, N))[:N] * g; st = lambda v: np.stack([v, 0 * v], 1).astype(float); two = lambda v, c: st(np.pad(codec(v, c, W), (0, N))[:N]); A = fit(a, 0); out[k][f"a{i}"] = two(A, "vorbis"); out[k][f"b{i}"] = two(fit(b, LAG[i]), "vorbis")
            if i < 3: out[k][f"m{i}"] = two(np.pad(A, (1600, 0))[:N], "aac")
        print("sound", i + 1, "short %.2f s" % (len(short) / SR), flush=True)
    for k, o in out.items(): os.makedirs(f"{W}/{k}", exist_ok=True); np.savez(f"{W}/{k}/cuts.npz", **o)
else:
    T = {}
    for k in KINDS:
        c, a, q = (open(f"{W}/{k}/{n}.txt").read() for n in ("changes", "addition", "control")); r0 = [float(v) for v in re.search(r"R0  start.*?\[(.*?)\]", c, re.S)[1].split()]; loud = [float(v) for v in re.findall(r"^pair .*?\(ii\) ([\d.]+), largest", c, re.M)]; spread = [float(v) for v in re.findall(r"^pair .*?\(iii\) ([\d.]+) on", c, re.M)]; pk = [(float(u), float(v)) for u, v in re.findall(r"^pair \d: best line-up \d+ samples, beat ([\d.]+); strongest 512 or more away ([\d.]+)", q, re.M)]
        best = re.search(r"X2 all best beats.*?\[\((\d+), ([\d.]+)\)", a); at = float(re.search(r"X2 beat 2048 all ([\d.]+)", a)[1]); T[k] = [r0, loud, spread, [u for u, _ in pk], [v / u for u, v in pk]]; print(f"{k:10s} left-over {np.mean(r0):.4f} ({min(r0):.4f}-{max(r0):.4f}) | loudness dB {np.mean(loud):.3f} ({min(loud):.2f}-{max(loud):.2f}) | spread dB {np.mean(spread):.2f} ({min(spread):.2f}-{max(spread):.2f}) | beat {np.mean(T[k][3]):.3f} ({min(T[k][3]):.3f}-{max(T[k][3]):.3f}) | flatness {np.mean(T[k][4]):.2f} ({min(T[k][4]):.2f}-{max(T[k][4]):.2f}) | over all beats: strongest at {best[1]} ({best[2]}), at 2048 {at}")
    n = ["left-over", "loudness", "spread", "beat", "flatness"]
    for k in KINDS[1:]: print(f"mean of the real pairs inside the range of {k}:", {m: bool(min(b) <= np.mean(a) <= max(b)) for m, a, b in zip(n, T["real"], T[k])})
