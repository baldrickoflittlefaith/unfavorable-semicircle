"""Test E of CHECKS.txt: is a piece of the phrase in ZUFCHO's left channel in another soundtrack at another speed? From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/zufcho-page/speeds.py > analysis/zufcho-page/speeds.txt      (about fifteen minutes; needs numpy and scipy)
4 kHz, 90 to 1,000 Hz, loud pitches evened out in both sounds. Speed 0.8: the other video plays the phrase at 0.8 of its speed here."""
import sys, glob, subprocess, numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import resample
import scipy.fft as sf
R = 4000; O = "one-offs/second-channel/"; A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"; g = lambda p: sorted(glob.glob(p))[0]; HULL = g(O + "*HULL*")
def dec(f, t=0, d=600, c=None):
    q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(t), "-t", str(d), "-i", f, "-map", "0:a:0", "-ar", str(R), "-ac", "2", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(q, np.float32).reshape(-1, 2).astype(float); return a.mean(1) if c is None else a[:, c]
def white(x):
    n = len(x); F = np.fft.rfft(x - x.mean()); f = np.fft.rfftfreq(n, 1 / R); p = uniform_filter1d(np.abs(F) ** 2, max(3, int(20 * n / R))); return np.fft.irfft(np.where((f > 90) & (f < 1000), F / np.sqrt(p + p.max() * 1e-5), 0), n)
Z = dec(g(O + "ZUFCHO*"), c=0); P = {"word at 0.45 s": (.45, .5), "word at 0.85 s": (.85, .5), "word at 1.20 s": (1.2, .5), "word at 1.85 s": (1.85, .5)}
depth = np.concatenate([np.r_[dec(f), np.zeros(R // 2)] for f in sorted(glob.glob("analysis/depth/sounds/*.flac"))])
S = {"DEPTH, 100 sounds": depth, "574016": dec(A + "♐574016.mp4"), "CREM": dec(g(O + "CREM*")), "LONE": dec(g(O + "LONE*")), "RAPID": dec(g(O + "*RAPID*"), 0, 60), "REDLOC": dec(g(O + "REDLOC*")), "DELOCK": dec(g("one-offs/first-channel/*DELOCK*")), "LOCK, left": dec(g("one-offs/first-channel/*LOCK-P5*"), 0, 300, 0)}
C = {"WINGSET": dec(g(O + "WINGSET*"), 5, 60), "RETIO": dec(g(O + "RETIO*"), 5, 60), "HULL": dec(HULL, 5, 100)}
full = Z[int(.4 * R):int(2.7 * R)]; slow = resample(full, int(len(full) / .8))
def plant(x, at, db): y = x.copy(); i = int(at * R); q = y[i:i + len(slow)]; y[i:i + len(slow)] += slow * q.std() / slow.std() * 10 ** (db / 20); return y
C |= {f"planted in {n}, {d:+d} dB": plant(x, at, d) for n, x, at in (("CREM", S["CREM"], 20), ("DEPTH", depth[:140 * R], 100.2)) for d in (6, 0, -10)}
SP = np.exp(np.arange(np.log(.5), np.log(2) + .001, .001)); print(len(SP), "speeds from 0.5 to 2;", ", ".join(f"{k} {len(v) / R:.0f} s" for k, v in (S | C).items()))
wz = white(Z); T = []
for n, (a, d) in P.items():
    for v in SP: p = wz[int(a * R):int((a + d) * R)]; p = resample(p, int(len(p) / v)); T.append((n, v, p / np.linalg.norm(p)))
best = {}
for name, x in (S | C).items():
    w = white(x).astype(np.float32); cs = np.r_[0, np.cumsum(w.astype(float) ** 2)]; out = {}; M = 1 << 16; H = M - int(4.7 * R)   # blocks of 16 s, each overlapping the next by the longest piece
    B = np.array([np.pad(w[k:k + M], (0, max(0, M - len(w[k:k + M])))) for k in range(0, len(w), H)]); F = sf.rfft(B, axis=1)
    for n, v, p in T:
        if name.startswith("planted") and not .75 < v < .85: continue
        for d, q in (("fwd", p), ("rev", p[::-1])):
            if len(q) >= len(w): continue
            c = sf.irfft(F * np.conj(sf.rfft(q.astype(np.float32), M)), M, axis=1)[:, :H].reshape(-1)[:len(w) - len(q) + 1]; e = (cs[len(q):] - cs[:-len(q)])[:len(c)]; r = np.abs(c) / np.sqrt(e + .05 * cs[-1] * len(q) / len(w) + 1e-12); i = int(r.argmax())
            if r[i] > out.get((n, d), (0,))[0]: out[n, d] = float(r[i]), v, i / R
    print(name); [print(f"   {n:15s} forwards {out[n, 'fwd'][0]:.3f} (speed {out[n, 'fwd'][1]:.3f}, {out[n, 'fwd'][2]:.2f} s)   backwards {out[n, 'rev'][0]:.3f}") for n in P if (n, "fwd") in out]; sys.stdout.flush()
