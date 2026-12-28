"""RUN's chords read from pooled repeats, with a planted control; the form's luck; the clocks of chords, echo and line (CHECKS.txt, 3rd change).
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-song/confirm.py RUN.mp4 > analysis/run-song/confirm.txt      (project folder; numpy, scipy, ffmpeg)"""
import sys, os, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.signal import resample_poly, butter, sosfiltfilt
import chords4 as A
from loop import load, r
x = load(sys.argv[1]); z = resample_poly(x, 1, 10, axis=0); mid = z.mean(1, keepdims=True); G = json.load(open(HERE + "/chords4.json")); p = G["length"]; rows = [g for g in G["chords"] if g[0] > 47]; st = [g[0] for g in rows]; rg = np.random.default_rng(6); nm = A.nm; f = lambda q: q.replace("maj7", "").replace("7", ""); T = dict(A.TEMPL); vocab = list(T)
get = lambda y, a: A.notes(y[int((a + .15) * r):int((a + p - .1) * r)])[0]
N = np.array([get(mid, a) for a in st]); pos = [0, 1, 2, 3] + [4, 5] * 4 + [0, 1, 2, 3] * 3; pos = np.array(pos); label = ["A1", "A2", "A3", "A4", "B1", "B2"]
print("POOLED: chord, likeness, runner-up | read from the other three places | strength of the 12 names, highest = 1 | notes 9 dB or more over the surroundings, mean of four")
for k in range(6):
    i = np.flatnonzero(pos == k); m = N[i].mean(0); q = A.chord(A.chroma(m + 3)); c = A.chroma(m + 3); o3 = [A.chord(A.chroma(N[[j for j in i if j != h]].mean(0) + 3))[0][1] for h in i]
    print(f"   {label[k]} {q[0][1]:6s} {q[0][0]:.2f}  {q[1][1]:6s} {q[1][0]:.2f} | {' '.join(o3)} | " + " ".join(f"{n}{v:.1f}" for n, v in zip(nm, c / c.max())) + " | " + " ".join(f"{nm[(A.LOW + j) % 12]}{(A.LOW + j) // 12 - 1}:{m[j]:.0f}" for j in range(len(m)) if m[j] >= 9))
# without assuming the form: likeness of the 12 strengths between pieces
C = np.array([A.chroma(n) for n in N]); C = C - C.mean(0); C /= np.sqrt((C ** 2).sum(1))[:, None]; S = C @ C.T; n = len(C); iu = np.triu_indices(n, 1); same = pos[iu[0]] == pos[iu[1]]; d = S[iu][same].mean() - S[iu][~same].mean(); luck = []
for _ in range(10000): q = rg.permutation(pos); s = q[iu[0]] == q[iu[1]]; luck.append(S[iu][s].mean() - S[iu][~s].mean())
print(f"\nREPEATS, from the strengths themselves: pieces at the same position {S[iu][same].mean():.2f}, others {S[iu][~same].mean():.2f}; positions in random order do as well in {100 * np.mean(np.array(luck) >= d):.2f}%")
seq = np.array([vocab.index(g[1]) for g in rows]); roots = [f(g[1]) for g in rows]; u = {v: i for i, v in enumerate(dict.fromkeys(roots))}; s = np.array([u[v] for v in roots]); fours = lambda s: max(sum(tuple(s[a:a + 4]) == tuple(s[b:b + 4]) for b in range(0, n - 3) if abs(b - a) >= 4) for a in range(n - 3) if len(set(s[a:a + 4])) >= 3)
lk = [fours(rg.permutation(s)) if True else 0 for _ in range(5000)]; print(f"   roots alone: one run of four with three or more different chords returns {fours(s)} times elsewhere; chords in random order: as often in {100 * np.mean(np.array(lk) >= fours(s)):.2f}%")
# control
LEV = [-11.6, -13.1, -14.4, -15.2, -16.8, -17.4, -18.1]; bp = sosfiltfilt(butter(4, [60, 500], "band", fs=r, output="sos"), mid, axis=0); hz0 = A.hz; ta = np.arange(len(mid)) / r; A.hz = lambda m: hz0(m + .5); print("\nCONTROL, random chords a quarter-tone off at the music's level, four places pooled:")
for off in (0, -6):
    ok = near = tot = 0
    for rep in range(15):
        y = mid.copy(); tr = {}
        for k in range(6):
            c = vocab[rg.integers(len(vocab))]; tr[k] = c; pc = np.flatnonzero(T[c]); root = nm.index(c[:2] if c[1:2] == "#" else c[:1]); ms = ([root + (48 if root < 1 else 36)] + [48 + i for i in pc] + [60 + i for i in rg.permutation(pc)])[:7]; lv = rg.permutation(LEV)
            for a in np.array(st)[pos == k]:
                i = slice(int(a * r), int((a + p) * r)); amp = np.sqrt(2) * bp[i].std()
                for m, l in zip(ms, lv): y[i, 0] += amp * 10 ** ((l + off) / 20) * np.sin(2 * np.pi * hz0(m + .5) * ta[i] + rg.uniform(0, 7))
        M = np.array([get(y, a) for a in st])
        for k in range(6): c = A.chord(A.chroma(M[pos == k].mean(0) + 3))[0][1]; ok += c == tr[k]; near += f(c) == f(tr[k]); tot += 1
    print(f"   {off:+d} dB: right {100 * ok / tot:.0f}%, without the seventh {100 * near / tot:.0f}% of {tot}")
A.hz = hz0
# clocks: each change dated by where before and after differ most
def date(a):
    best = []
    for t in np.arange(a - .8, a + .81, .05): u = A.notes(mid[int((t - 1.4) * r):int((t - .02) * r)])[0]; v = A.notes(mid[int((t + .02) * r):int((t + 1.4) * r)])[0]; best.append(np.abs(np.clip(u, 6, 25) - np.clip(v, 6, 25)).mean())
    return a - .8 + .05 * int(np.argmax(best)), max(best) / np.median(best)
D = np.array([date(a)[0] for a in st[1:]]); k = np.arange(1, len(st)); print("\nCLOCKS. Changes, each dated alone (s):", np.round(D, 2).tolist())
def fit(k, D):                       # line through the dates, middle of all slopes
    s = np.median([(D[j] - D[i]) / (k[j] - k[i]) for i in range(len(k)) for j in range(i + 1, len(k))]); return s
bs = [fit(np.sort(i), D[np.sort(i)]) if 0 else np.polyfit(k[i], D[i], 1)[0] for i in (rg.integers(0, len(k), len(k)) for _ in range(2000)) if len(set(i)) > 5]; P = fit(k, D); print(f"   chord length {P:.3f} s (redrawn dates, middle 95%: {np.percentile(bs, 2.5):.3f} to {np.percentile(bs, 97.5):.3f}); first half {fit(k[:12], D[:12]):.3f}, second {fit(k[12:], D[12:]):.3f}")
for T0, w in ((33215.4, "0:48 to 1:35"), (33157.2, "1:35 to 1:48, 1:56 to 2:08")): print(f"   echo {T0 / 44100:.4f} s ({w}): chord = {P / (T0 / 44100):.3f} echoes; 16/3 = 5.333 would be an echo of three sixteenths of the chord")
tp = np.array([104.0, 111.9, 119.0, 126.6, 134.2, 141.7]); q, cv = np.polyfit(np.arange(6), tp, 1, cov=True); print(f"   line's high note every {q[0]:.2f} s, standard error {np.sqrt(cv[0, 0]):.2f}; ten echoes 7.52; two chords {2 * P:.2f}. High note after the start of its chord (s):", [round(float(v - max(a for a in st if a <= v)), 1) for v in tp])
