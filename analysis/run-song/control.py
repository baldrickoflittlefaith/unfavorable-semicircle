"""Planted chords a quarter-tone off the music's own tuning, read by both programs moved by a quarter-tone (CHECKS.txt, 2nd change).
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-song/control.py RUN.mp4 > analysis/run-song/control.txt      (project folder; numpy, scipy, ffmpeg)"""
import sys, os, json, io, contextlib; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.signal import resample_poly, butter, sosfiltfilt
import chords4 as A
from loop import load, r
with contextlib.redirect_stdout(io.StringIO()): import chords_b as B
nm = A.nm; hz0 = A.hz; LEV = [-11.6, -13.1, -14.4, -15.2, -16.8, -17.4, -18.1]      # chords4.txt
x = load(sys.argv[1]); mid = resample_poly(x, 1, 10, axis=0).mean(1, keepdims=True); bp = sosfiltfilt(butter(4, [60, 500], "band", fs=r, output="sos"), mid, axis=0); rg = np.random.default_rng(11); T = dict(A.TEMPL); vocab = list(T); f = lambda q: q.replace("maj7", "").replace("7", "")
raw0 = B.raw.copy(); starts = [g[0] for g in B.rows]; p = B.G["length"]; A.hz = lambda m: hz0(m + .5); B.at = np.searchsorted(B.freq, 440 * 2 ** ((B.q + .5 - 69) / 12))
for off in (0, -6, None):
    s4 = []; sb = []
    for rep in range(6 if off is not None else 1):
        y = mid.copy(); B.raw = raw0.copy(); tb = np.arange(len(raw0)) / B.SR; ta = np.arange(len(mid)) / r; truth = []
        for a in starts:
            c = vocab[rg.integers(len(vocab))]; truth.append(c); pc = np.flatnonzero(T[c]); root = nm.index(c[:2] if c[1:2] == "#" else c[:1]); ms = [root + (48 if root < 1 else 36)] + [48 + i for i in pc] + [60 + i for i in rg.permutation(pc)]; ms = ms[:7]
            if off is None: continue
            i = slice(int(a * r), int((a + p) * r)); j = slice(int(a * B.SR), int((a + p) * B.SR)); amp = np.sqrt(2) * bp[i].std()
            for m, l in zip(ms, rg.permutation(LEV)[:len(ms)]): ph = rg.uniform(0, 7); g = amp * 10 ** ((l + off) / 20); y[i, 0] += g * np.sin(2 * np.pi * hz0(m + .5) * ta[i] + ph); B.raw[j] += (g * np.sin(2 * np.pi * hz0(m + .5) * tb[j] + ph))[:, None].astype("f4")
        for a, c in zip(starts, truth):
            u = A.chord(A.chroma(A.notes(y[int((a + .15) * r):int((a + p - .1) * r)])[0]))[0][1]; v = B.name(B.octave(a, a + p)[0])[0][1]; s4.append((u == c, f(u) == f(c), f(u) == f(v))); sb.append((v == c, f(v) == f(c)))
    q = 100 * np.mean(s4, 0); w = 100 * np.mean(sb, 0); print("nothing planted (moved programs, luck):" if off is None else f"planted at the music's level {off:+d} dB:", f"first program {q[0]:.0f}% right, {q[1]:.0f}% without the seventh; second {w[0]:.0f}%, {w[1]:.0f}%; the two agree without the seventh in {q[2]:.0f}% ({len(s4)} chords)")
