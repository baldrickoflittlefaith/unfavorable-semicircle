"""snb18.py: test B2. +BROTHER's 11 sounds: rows of a picture at 16 to 20,000 samples, and the line near 2,430 Hz. Marks in CHECKS.txt.   python -B snb18.py > snb18.txt"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan18 as s, scipy.fft as sf
R = 44100; rng = np.random.default_rng(18); tot = []
for name, f in [i for i in s.items() if i[0].startswith("⊕ BROTHER")]:
    X = np.concatenate([x for _, x in s.stream(f)]); mono = np.array_equal(X[:, 0], X[:, 1]); rows = []; line = []
    for ch in (0,) if mono else (0, 1):
        x = X[:, ch] * 128
        for i in range(0, len(x) - s.N + 1, s.N):
            y = x[i:i + s.N].astype("f4"); y = y - y.mean()
            if y.std() < .2: continue
            F = sf.rfft(y, 1 << 18); a = sf.irfft(F.real ** 2 + F.imag ** 2, 1 << 18)[:80001]; c = np.concatenate([[0], np.cumsum(y.astype("f8") ** 2)]); k = np.arange(80001); r = a / np.sqrt(c[s.N - k] * (c[s.N] - c[k]) + 1e-9); z = np.flatnonzero(r[:20001] < .3)
            if not len(z): continue
            b = r[:20001].copy(); b[:max(16, z[0])] = -1; j = int(b.argmax()); m = min(8, 80000 // j)
            if m >= 2: rows.append((i // R, ch, j, float(r[j]), float(r[2 * j - 1:2 * j + 2].max()), float(r[max(0, m * j - 4):m * j + 5].max())))
        S = np.zeros(R * 2 + 1); w = np.hanning(4 * R)
        for i in range(0, len(x) - 4 * R + 1, 2 * R): S += np.abs(np.fft.rfft(x[i:i + 4 * R] * w))[:R * 2 + 1] ** 2
        db = 10 * np.log10(S + 1e-9); fr = np.arange(len(S)) / 4; h = lambda f0: db[max(0, round(f0 * 4) - 3):round(f0 * 4) + 4].max() - np.median(db[round(f0 * 4) - 80:round(f0 * 4) + 81])
        u = np.flatnonzero((fr >= 2350) & (fr <= 2500)); p = u[int(db[u].argmax())]; q = u[int(np.argmax([db[v] - np.median(db[v - 80:v + 81]) for v in u]))]; f0 = fr[q]
        def comb(b): return sum(h(b * m) >= 6 for m in range(2, 10))
        rnd = [comb(v) for v in rng.uniform(200, 300, 200)]; line.append("%s: strongest line %.2f Hz, %.1f dB over its surroundings; tenth %.2f Hz has %d of 8 lower multiples (2 to 9) 6 dB up; 200 other spacings: median %d, highest %d" % ("LR"[ch] if not mono else "both", f0, h(f0), f0 / 10, comb(f0 / 10), np.median(rnd), max(rnd)))
    good = [r for r in rows if r[3] >= .5 and r[3] - r[4] >= .05 and r[3] - r[5] >= .15]; runs = [a for a, b, c in zip(good, good[1:], good[2:]) if a[1] == b[1] == c[1] and b[0] - a[0] == 4 and c[0] - b[0] == 4 and abs(a[2] - b[2]) <= max(1, a[2] / 2000) and abs(c[2] - b[2]) <= max(1, a[2] / 2000)]
    print(name.split("-")[0], "%s, %d stretches, %d with likeness 0.5 or more, %d that also fall with 2 and 8 rows, %d in runs of three: %s" % ("both sides alike" if mono else "two sides", len(rows), sum(r[3] >= .5 for r in rows), len(good), len(runs), runs[:4])); print("\n".join("     " + l for l in line), flush=True)
