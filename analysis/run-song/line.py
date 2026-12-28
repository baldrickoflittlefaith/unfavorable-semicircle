"""The broad line over RUN's chords, 1:38 to 2:25 (CHECKS.txt, 1st change): height, return, swing, overtones.
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-song/line.py RUN.mp4 > analysis/run-song/line.txt      (project folder; numpy, scipy, ffmpeg)"""
import sys, os, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.signal import stft, resample_poly, butter, sosfiltfilt
from loop import load, r
x = load(sys.argv[1]); z = resample_poly(x, 1, 10, axis=0).mean(1); rg = np.random.default_rng(4); st = lambda f: 69 + 12 * np.log2(f / 440); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
g = np.arange(60, 92, .1); f, t, Z = stft(z, r, nperseg=1764, noverlap=1764 - 441, nfft=8820); P = np.array([np.interp(hz(g), f, abs(Z[:, k]) ** 2) for k in range(Z.shape[1])]); P /= np.median(P, 1)[:, None]      # 0.4 s windows, every 0.1 s
W = np.minimum(P, 30); k9 = np.ones(18) / 18; S = np.array([np.convolve(w, k9, "same") for w in W]); use = (g > 63.9) & (g < 69.2)      # strength within 1.8 semitones: a broad line, not a held note
S = np.array([np.convolve(S[:, j], np.ones(5) / 5, "same") for j in range(S.shape[1])]).T; c = g[use][S[:, use].argmax(1)]; h = S[:, use].max(1) / np.median(S[:, use], 1)
band = (g > 63.5) & (g < 69.7); share = np.array([w[band].sum() / w.sum() for w in P])
for a, b in ((48, 95), (100, 122), (122, 145)): i = (t > a) & (t < b); print(f"{a} to {b} s: the line's band (E4 to A4) holds {100 * share[i].mean():.0f}% of the strength from C4 to F#6")
print("\nHEIGHT every 0.5 s, 1:39 to 2:25 (semitones: 65 F4, 66 F#4, 67 G4, 68 G#4)"); print(" ".join(f"{u:.1f}:{np.median(c[(t >= u) & (t < u + .5)]):.1f}" for u in np.arange(99, 145, .5)))
def ret(a, b, X=None):
    i = (t >= a) & (t < b); v = np.log(S[i][:, use]) if X is None else X; v = v - v.mean(0); o = []
    for l in range(40, 121): u, w = v[:-l], v[l:]; o.append((u * w).sum() / np.sqrt((u ** 2).sum() * (w ** 2).sum()))
    return np.array(o)
print("\nRETURN: likeness of the band with itself, 4 to 12 s later")
for a, b in ((100, 145), (48, 95)): o = ret(a, b); q = np.argsort(o)[::-1][:3]; print(f"   {a} to {b} s: highest {o.max():.2f} at {4 + .1 * o.argmax():.1f} s;", " ".join(f"{4 + .1 * l:.1f}:{o[l]:.2f}" for l in range(0, 81, 4)))
G4 = (t > 100) & (t < 145); hi = (S[:, (g > 67.6) & (g < 68.6)].mean(1) / S[:, use].mean(1)); hs = np.convolve(hi, np.hanning(9) / 4, "same"); pk = [k for k in np.flatnonzero(G4) if hs[k] == hs[max(0, k - 25):k + 26].max()]; tp = np.array([t[k] for k in pk]); print("   times of the high note (G#4):", np.round(tp, 1).tolist(), "strength", np.round(hs[pk], 2).tolist())
n = np.arange(len(tp)); s, q = np.polyfit(n, tp, 1); e = tp - s * n - q; se = np.sqrt((e ** 2).sum() / max(1, len(n) - 2) / ((n - n.mean()) ** 2).sum()); print(f"   even spacing: {s:.2f} s, standard error {se:.2f}; scatter {e.std():.2f} s; ten echoes = 7.52 to 7.53 s, two chords = 8.05 s")
# swing: a tone whose pitch swings evenly, against pieces of 0.7 s
b = sosfiltfilt(butter(4, [290, 470], "band", fs=r, output="sos"), z)[::4]; rr = r / 4; L = int(.7 * rr); tt = np.arange(L) / rr; hn = np.hanning(L); rates = np.arange(2, 10.1, .5); deps = (.4, .8, 1.2, 1.6); cen = np.arange(64.5, 69, .25)
from scipy.signal import hilbert
hb = hilbert(b); bank = {}
for v in rates:
    for d in deps: ph = 2 * np.pi * np.cumsum(hz(cen[:, None, None] + d * np.sin(2 * np.pi * v * tt + np.arange(0, 2 * np.pi, np.pi / 4)[None, :, None])), -1) / rr; bank[v, d] = (np.exp(-1j * ph) * hn).reshape(-1, L)
flat = np.exp(-2j * np.pi * hz(np.arange(64, 69.5, .1))[:, None] * tt) * hn
def swing(a, e):
    o = []
    for u in np.arange(a, e - .7, .35):
        s = hb[int(u * rr):int(u * rr) + L]; en = (abs(s) ** 2).sum() * (hn ** 2).sum(); k = {q: (abs(B @ s) ** 2).max() / en for q, B in bank.items()}; q = max(k, key=k.get); o.append((q[0], q[1], k[q], (abs(flat @ s) ** 2).max() / en))
    return np.array(o)
print("\nSWING: share of the band's strength explained by one swinging tone, by one steady tone; the rate chosen (2 to 10 a second)")
for a, e in ((50, 95), (100, 122), (122, 145)): o = swing(a, e); print(f"   {a} to {e} s: swinging {o[:, 2].mean():.2f}, steady {o[:, 3].mean():.2f}; swinging wins by half in {100 * (o[:, 2] > 1.5 * o[:, 3]).mean():.0f}%; rates", {float(v): int((o[:, 0] == v).sum()) for v in rates}, "| widths", {d: int((o[:, 1] == d).sum()) for d in deps})
# planted: the same line with swing 5.5 a second and overtones, into 50 to 95 s
# overtones
f2, t2, Z2 = stft(z, r, nperseg=1764, noverlap=1764 - 441, nfft=8820); lg = np.log(abs(Z2) ** 2 + 1e-12); i = np.flatnonzero((t > 122) & (t < 145)); c2 = np.convolve(c, np.ones(5) / 5, "same")
def along(mult, sh, k=0):
    o = []
    for n in i:
        m = c2[i[(n - i[0] + sh) % len(i)]] + k; fr = mult * hz(np.arange(m - .8, m + .81, .2)); o.append(np.interp(fr, f2, lg[:, n]).mean() - np.interp(mult * hz(np.arange(62, 72, .2)), f2, lg[:, n]).mean())
    return 10 / np.log(10) * np.mean(o)
print("\nOVERTONES, 2:02 to 2:25: strength along n times the line's height against the same path begun elsewhere (dB)")
for m in (1, 2, 3, 4): v = along(m, 0); w = np.array([along(m, s) for s in range(15, len(i) - 15, 5)]); print(f"   {m} times: {v:+.1f}, elsewhere {w.mean():+.1f} (highest {w.max():+.1f})")
