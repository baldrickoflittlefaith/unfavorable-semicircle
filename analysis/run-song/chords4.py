"""RUN's chords, one for each 4 seconds (CHECKS.txt, 2). First program.
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-song/chords4.py RUN.mp4 > analysis/run-song/chords4.txt      (project folder; numpy, scipy, ffmpeg)"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.signal import resample_poly
from loop import load, predict, SEC, r, R
nm = "C C# D D# E F F# G G# A A# B".split(); hz = lambda m: 440 * 2 ** ((m - 69) / 12); LOW, HIGH = 31, 76
def spec(s, n=None):
    n = n or len(s); P = np.abs(np.fft.rfft(s * np.hanning(len(s))[:, None], 4 * n, axis=0)) ** 2; return np.fft.rfftfreq(4 * n, 1 / r), P.sum(1)
def notes(s):
    """dB of each semitone (within a third) over the middle of the two semitones around it; and its cents"""
    f, P = spec(s); o = []; ct = []
    for m in range(LOW, HIGH):
        a, b = np.searchsorted(f, [hz(m - .33), hz(m + .33)]); c, d = np.searchsorted(f, [hz(m - 1.5), hz(m + 1.5)]); k = a + int(P[a:b].argmax()); o.append(10 * np.log10(P[k] / np.median(P[c:d]))); ct.append(100 * (69 + 12 * np.log2(f[k] / 440) - m))
    return np.array(o), np.array(ct)
def grid(z, a, b):
    """length and start of the chords from the changes alone: how much 1 s before differs from 1 s after"""
    h = .1; t = np.arange(a + 1, b - 1, h); S = []
    for q in np.arange(a, b, h): v = notes(z[int(q * r):int((q + 1.) * r)])[0]; S.append(np.clip(v, 6, 25))
    S = np.array(S); D = np.array([np.abs(S[k] - S[k - 10]).mean() for k in range(10, len(S))]); D = D - D.mean(); tt = a + np.arange(10, len(S)) * h
    best = max((float(np.interp(np.arange(s, b - 2, p), tt, D).mean()), p, s) for p in np.arange(3.0, 5.001, .01) for s in np.arange(a + 1, a + 1 + p, .05)); lst = {}
    for p in np.arange(3, 5.001, .01): lst[round(float(p), 2)] = max(float(np.interp(np.arange(s, b - 2, p), tt, D).mean()) for s in np.arange(a + 1, a + 1 + p, .1))
    return best, lst, tt, D
KIND = {"": (0, 4, 7), "m": (0, 3, 7), "maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10), "7": (0, 4, 7, 10), "sus4": (0, 5, 7), "dim": (0, 3, 6)}
TEMPL = [(nm[k] + s, np.isin(np.arange(12), [(k + i) % 12 for i in v]) / np.sqrt(len(v))) for k in range(12) for s, v in KIND.items()]
def chroma(o): return np.array([np.clip(o[[i for i in range(len(o)) if (LOW + i) % 12 == c]] - 9, 0, 16).sum() for c in range(12)])
def chord(c):                       # cosine of the 12 strengths with each chord
    c = c / (np.sqrt((c ** 2).sum()) + 1e-9); return sorted(((float(c @ t), n) for n, t in TEMPL), reverse=True)
def table(z, t0, p, n, rg, reps=200):
    rows = []
    for k in range(n):
        a = t0 + k * p; s = z[int((a + .15) * r):int((a + p - .1) * r)]; o, ct = notes(s); q = chord(chroma(o)); L = r // 2; K = len(s) // L; hit = []
        for _ in range(reps):
            i = rg.integers(0, K, K); P = 0; w = np.ones(len(s)); w[:] = 0
            for j in i: w[j * L:(j + 1) * L] += 1
            hit.append(chord(chroma(notes(s * np.sqrt(w)[:, None])[0]))[0][1])
        low = [m for m in range(LOW, 56) if o[m - LOW] >= 11]; rows.append((a, q[0][1], np.mean([h == q[0][1] for h in hit]), q[1][1], q[0][0] - q[1][0], nm[low[0] % 12] + str(low[0] // 12 - 1) if low else "-", o, ct))
    return rows
if __name__ == "__main__":
    x = load(sys.argv[1]); z = resample_poly(x, 1, 10, axis=0); mid = z.mean(1, keepdims=True); rg = np.random.default_rng(1); sub = z.copy()
    for a, b, T in SEC[1:]: sub[int(a * r):int(b * r)] = predict(z, a, b, T)[int(a * r):int(b * r)]
    sub = sub.mean(1, keepdims=True)
    for a, b in ((48, 144), (48, 95), (95, 144)): g = grid(mid, a, b); top = sorted(g[1].items(), key=lambda v: -v[1])[:6]; print(f"GRID {a} to {b} s: length {g[0][1]:.2f} s, first change {g[0][2]:.2f} s, strength {g[0][0]:.2f}; best lengths {top}")
    g = grid(mid, 48, 144)[0]; p = g[1]; t0 = g[2]
    while t0 - p > 24: t0 -= p
    n = int((145.4 - t0) / p)
    for name, y in (("SUM L+R", mid), ("ECHO SUBTRACTED", sub)):
        print("\n" + name + f"   start, chord, share of redraws, runner-up, distance, lowest note | notes 11 dB or more over the surroundings")
        T = table(y, t0, p, n, rg, 60)
        for a, c, h, c2, d, l, o, ct in T: print(f"{a:6.1f} {c:4s} {100 * h:3.0f}% {c2:4s} {d:.2f} {l:4s}|", " ".join(f"{nm[(LOW + i) % 12]}{(LOW + i) // 12 - 1}:{o[i]:.0f}" for i in range(len(o)) if o[i] >= 11))
        i = [(ct[j], o[j]) for q in T if q[0] > 47 for ct, o in [(q[7], q[6])] for j in range(len(o)) if o[j] >= 14]; v = np.array(i); bs = [np.average(v[k, 0], weights=v[k, 1]) for k in rg.integers(0, len(v), (2000, len(v)))]; print(f"TUNING: {np.average(v[:, 0], weights=v[:, 1]):.1f} hundredths of a semitone from A = 440 (middle 95%: {np.percentile(bs, 2.5):.1f} to {np.percentile(bs, 97.5):.1f}; {len(v)} notes; scatter {v[:, 0].std():.0f})")
        if name[0] == "S": keep = T
    json.dump({"start": t0, "length": p, "chords": [[round(float(q[0]), 2), q[1], float(q[2]), q[3], q[5]] for q in keep]}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "chords4.json"), "w"), indent=0)
    # level of the music's notes: strongest line of each chord note against the whole band of 60 to 500 Hz
    from scipy.signal import butter, sosfiltfilt
    bp = lambda y: sosfiltfilt(butter(4, [60, 500], "band", fs=r, output="sos"), y, axis=0); mb = bp(mid); lv = []; tone = lambda s, m: (lambda f, P: P[(f > hz(m - .33)) & (f < hz(m + .33))].max())(*spec(s))
    for a, c, *_ in keep:
        if a < 47: continue
        s = mb[int((a + .15) * r):int((a + p - .1) * r)]; ref = np.sin(2 * np.pi * 200 * np.arange(len(s)) / r)[:, None] * np.sqrt(2) * s.std(); pr = spec(ref)[1].max(); t = dict(TEMPL)[c]; v = sorted([10 * np.log10(tone(s, m) / pr) for m in range(41, 71) if t[m % 12]], reverse=True); lv.append(v[:7])
    lev = np.median(np.array(lv), 0); print("\nLEVEL of the seven strongest chord notes of a piece against the band of 60 to 500 Hz, dB, middle over the pieces:", np.round(lev, 1).tolist())
    print("CONTROL. Random chords of the 84 laid into the noise at these levels: bass, three or four notes an octave higher, two more above. Right = same root and kind; near = the same but for the seventh")
    vocab = [n for n, _ in TEMPL]; res = {}
    for how in ("added", "added before a limiter"):
        for reg, slots in (("0:11 to 0:23", (11.0, 15.0, 19.0)), ("0:24 to 0:45", (24.5, 28.5, 32.5, 36.6, 40.6)), ("0:24 to 0:36", (24.5, 28.5, 32.5))):
            ok = near = tot = 0
            for _ in range(20):
                for a in slots:
                    c = vocab[rg.integers(len(vocab))]; pc = [i for i in range(12) if dict(TEMPL)[c][i] > 0]; root = nm.index(c[:2] if c[1:2] == "#" else c[:1]); ms = [36 + root if root > 5 else 48 + root - (12 if root > 0 else 0)] + [48 + i for i in pc] + [60 + i for i in rg.permutation(pc)[:2]]; ms = [m if m > 36 else m + 12 for m in ms]
                    i = slice(int((a + .15) * r), int((a + p - .1) * r)); s = mid[i].copy(); L = np.r_[lev, [lev[-1]] * 3][rg.permutation(len(ms))]; t = np.arange(len(s)) / r; b = mb[i].std(); add = sum(np.sqrt(2) * b * 10 ** (l / 20) * np.sin(2 * np.pi * hz(m) * t + rg.uniform(0, 7)) for m, l in zip(ms, L))[:, None]
                    if how != "added": y = np.clip(2.5 * s + 2.5 * add / max(1e-9, np.mean(abs(2.5 * s) < 1)) * .8, -1, 1)
                    else: y = s + add
                    got = chord(chroma(notes(y)[0]))[0][1]; f = lambda q: q.replace("maj7", "").replace("7", ""); ok += got == c; near += f(got) == f(c); tot += 1
            print(f"   {how}, {reg}: right {100 * ok / tot:.0f}%, near {100 * near / tot:.0f}% of {tot} (luck 1.2% and about 3%)")
