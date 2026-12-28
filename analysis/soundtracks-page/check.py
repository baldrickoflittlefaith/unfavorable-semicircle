"""One main number for each kind of soundtrack, measured again from the saved videos with code of its own. Run from the project folder:
  OMP_NUM_THREADS=1 nice python3 -B analysis/soundtracks-page/check.py > analysis/soundtracks-page/check.txt
Likeness is the correlation of two waves at the best shift: 1 is identical, 0 unrelated. "Elsewhere" is the best score more than half a second (or half the piece) away from the best place."""
import glob, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt, resample_poly
A = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/"; O = "one-offs/second-channel/"; Y = "archive-org/unfavorablesemicircle_201912/youtube2/"; C1 = "archive-org/first-channel-clips/original/"
g = lambda p: sorted(glob.glob(p))[0]
def dec(f, c=0, r=44100, t=0, d=None):
    q = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(t), "-i", f, *(["-t", str(d)] if d else []), "-map", "0:a:0", "-af", f"pan=mono|c0=c{c},aresample={r}", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout; return np.frombuffer(q, np.float32).astype(float)
def slide(x, u):
    u = u - u.mean(); n = len(u); N = 1 << (len(x) + n).bit_length(); q = np.fft.irfft(np.fft.rfft(x, N) * np.conj(np.fft.rfft(u, N)), N)[:len(x) - n + 1]; s, e = np.r_[0, np.cumsum(x)], np.r_[0, np.cumsum(x * x)]; v = e[n:] - e[:-n] - (s[n:] - s[:-n]) ** 2 / n; return q / np.sqrt(np.maximum(v, v.max() * 1e-4) * (u @ u))
def two(q, away): j = int(q.argmax()); w = q.copy(); w[max(0, j - away):j + away] = -1; return j, q[j], w.max()
band = lambda x, lo, hi, r: sosfiltfilt(butter(4, [lo, hi], "band", fs=r, output="sos"), x)
print("VOICE"); r = 16000; full = dec(g("viewer/review/source/*100453-*"), 0, r); u = dec(g(C1 + "*535348-*"), 0, r); k = np.flatnonzero(abs(u) > 1e-3); j, a, b = two(slide(full, u[k[0]:k[-1]]), r // 2); print(f"  535348 in the full reading: {a:.4f} at {j / r:.2f} s; elsewhere {b:.2f}")
P = np.abs(np.fft.rfft(full * np.hanning(len(full)))) ** 2; f = np.fft.rfftfreq(len(full), 1 / r); e = lambda lo, hi: 10 * np.log10(P[(f >= lo) & (f < hi)].mean()); print(f"  full reading, power per Hz: 200 to 1,600 Hz {e(200, 1600):.0f} dB, 1,800 to 4,700 Hz {e(1800, 4700):.0f} dB, 5,000 to 7,500 Hz {e(5000, 7500):.0f} dB")
print("STATIC"); x = band(dec(g(A + "Twitter/CAB series/\u2650CAB 0 - *")), 6500, 10000, 44100); m = len(x) // 441; L = 20 * np.log10(np.sqrt((x[:m * 441].reshape(m, 441) ** 2).mean(1)) + 1e-4)
L = np.maximum(L, L.max() - 40); best = None
for w in range(46, 57):
    for s in range(0, m - 8 * w + 1):
        k = np.clip((np.arange(m) - s) // w, -1, 8); v = np.array([L[k == i].mean() for i in range(8)]); hi = np.r_[False, v > (v.min() + v.max()) / 2, False][k + 1]; e = ((L - np.where(hi, L[hi].mean(), L[~hi].mean())) ** 2).sum()   # two levels only, silence outside the eight slots
        if best is None or e < best[0]: best = (e, s, w, v)
print("  CAB 0: eight slots of", best[2] / 100, "s from", best[1] / 100, "s; mean level of each, dB (cut off 40 dB below the loudest):", np.round(best[3]).astype(int).tolist())
print("MUSIC"); r = 4000; d1, r1 = dec(g("one-offs/first-channel/*DELOCK*"), 0, r), dec(g(O + "REDLOC*"), 0, r); print(f"  lengths: DELOCK {len(d1) / r:.1f} s, REDLOC {len(r1) / r:.1f} s, ratio {len(r1) / len(d1):.3f}")
print("TEXT"); lines = {}
for name, f, c, cps, t, d in (("CULLET", "one-offs/ot-channel/*CULLET*", 0, 300, 3600, 40), ("FEND 12", Y + "*FEND 12-*", 0, 100, 280, 40), ("CLEAN 0, right", Y + "*CLEAN 0-*", 1, 300, 60, 40), ("HULL", O + "*HULL*", 0, 300, 0, 20), ("GOLDEN", O + "*GOLDEN*", 0, 300, 3600, 40)):
    x = dec(g(f), c, 44100, t, d) * 128 + 128; X = np.abs(np.fft.rfft(x - x.mean())) ** 2; q = np.fft.rfftfreq(len(x), 1 / 44100); s = 44100 // cps; print(f"  {name}: values {np.percentile(x, .5):.0f} to {np.percentile(x, 99.5):.0f}, mean {x.mean():.1f}; {100 * X[q > cps / 2 * 1.1].sum() / X.sum():.1f}% of the energy above {cps / 2:.0f} Hz")
    if name == "CULLET":
        good = []
        for p in range(0, s, 7):
            v = x[p::s]; h = [chr(int(i)) for i in np.clip(np.round(v), 0, 255)]; good.append((sum(ch in "0123456789,\n" for ch in h) / len(h), p))
        fr, p = max(good); v = x[p::s]; al = np.array([10, 13, 44, *range(48, 58)]); w = "".join(chr(al[abs(al - z).argmin()]) for z in v); T = [z for z in w.replace("\r", "\n").split("\n")[1:-1] if z]; ok = sum(len(z.split(",")) == 3 and all(y.isdigit() and int(y) < 256 for y in z.split(",")) for z in T); print(f"    at the best of {len(good)} starts {100 * fr:.0f}% of values round to a digit, comma or line break; nearest such character: {len(T)} lines, {ok} are three numbers from 0 to 255. First four: {T[:4]}")
        lines = lambda v: (lambda T: (len(T), sum(len(z.split(",")) == 3 and all(y.isdigit() and int(y) < 256 for y in z.split(",")) for z in T)))([z for z in "".join(chr(al[abs(al - z).argmin()]) for z in v).replace("\r", "\n").split("\n")[1:-1] if z]); g1 = np.random.default_rng(1)
        S20 = [lines(g1.permutation(v)) for _ in range(20)]; print(f"    the same values in 20 random orders, read alike: {min(k for _, k in S20)} to {max(k for _, k in S20)} such lines of {min(n for n, _ in S20)} to {max(n for n, _ in S20)}")
        W2 = [lines(x[(np.arange(int(len(x) / 147 * .98)) * 147 * k).astype(int)]) for k in (.99, 1.01)]; print(f"    read 1% too fast and too slow: {W2[0][1]} of {W2[0][0]} and {W2[1][1]} of {W2[1][0]}")
    if name.startswith("CLEAN"):
        y = x - x.mean(); ac = np.fft.irfft(np.abs(np.fft.rfft(y, 1 << 22)) ** 2)[:44100 // 5]; j = 1500 + int(ac[1500:5000].argmax()); print(f"    repeats every {j} values = {j / 147:.2f} characters, likeness {ac[j] / ac[0]:.3f}")
print("FILE"); fb = np.fromfile("analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset", "u1").astype(float); f = g(C1 + "*917263-*"); LR = [dec(f, c)[:42000] for c in (0, 1)]; bst = (0,); fq = np.fft.rfftfreq(42000, 1 / 44100)
for ph in np.arange(0, 8.82, .25):   # shift both channels by a part of a value, then take 5,000 values a second with a proper filter
    z = np.stack([resample_poly(np.fft.irfft(np.fft.rfft(q) * np.exp(2j * np.pi * fq * ph / 44100), 42000), 50, 441) for q in LR], 1).ravel()
    for i in range(330, 400):
        o, n = 48, min(len(z) - i, 8284); a = np.corrcoef(z[i:i + n], fb[o:o + n])[0, 1]
        if a > bst[0]: bst = (a, z[i:i + n], n)
z, w = bst[1], fb[48:48 + bst[2]]; print(f"  917263 against Blueprint_Effect_Fire.uasset, {bst[2]} bytes from byte 48: {bst[0]:.3f}; the same bytes moved round by 100 or more: {max(abs(np.corrcoef(z, np.roll(w, s))[0, 1]) for s in range(100, len(w) - 100, 13)):.3f}")
print("HANDSHAKE"); H = band(dec(g(O + "ZUFCHO*"), 1, 44100, 2.71, 1.2), 60, 3500, 44100)[4410:int(1.08 * 44100)]
for n, f, c, t, d, a, b in (("CAB 267", A + "Twitter/CAB series/*CAB 267 -*", 0, 0, 5, 0, 1), ("RUN, start", A + "Third YouTube/*RUN*", 0, 0, 5, 0, 1), ("DUAL 0, start, second half", Y + "*DUAL 0*", 0, 0, 5, .55, 1), ("HARVEST, start, second part", O + "*HARVEST*", 0, 0, 5, .45, 1), ("LOCUS 12, 5 s from 1:00", Y + "*LOCUS 12-*", 0, 60, 5, 0, 1), ("COEF, 5 s from 1:00", A + "Third YouTube/*COEF*", 0, 60, 5, 0, 1)):
    x = band(np.r_[np.zeros(2000), dec(g(f), c, 44100, t, d), np.zeros(2000)], 60, 3500, 44100); u = H[int(a * len(H)):int(b * len(H))]; print(f"  {n}: {abs(slide(x, u)).max():.3f}")
print("DEPTH RECORDING"); r = 8000; x = dec(g(A + "Twitter/\u2650574016*"), 0, r); S = {}
for f in sorted(glob.glob("analysis/depth/sounds/*.flac")): u = dec(f, 0, r); u = u[len(u) // 2 - int(.8 * r):len(u) // 2 + int(.8 * r)]; q = slide(x, u); S[f[-8:-5]] = (q.max(), int(q.argmax()) / r) if u.std() > 1e-3 else (0, 0)
T = sorted(S.items(), key=lambda v: -v[1][0]); print("  DEPTH's sounds in 574016, middle 1.6 s of each, best first:", ", ".join(f"{k} {v[0]:.3f} at {v[1]:.1f} s" for k, v in T[:11])); print("  in order of time:", " ".join(k for k, v in sorted(T[:9], key=lambda v: v[1][1])))
