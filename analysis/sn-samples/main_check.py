"""A third check, by the lead: slow one short sound by each of 401 speeds, slide it along the whole other soundtrack (raw wave, 150 to 4,000 Hz, no equaliser), and report the best match. Also draws matches.png.
nice python3 -B analysis/sn-samples/main_check.py"""
import glob, subprocess, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import resample, fftconvolve
R = 16000
def rd(g, c): f = sorted(glob.glob(g))[0]; return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-af", f"pan=mono|c0=c{c},highpass=f=150,lowpass=f=4000", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
def slide(x, t): t = t - t.mean(); n = len(t); s = np.r_[0, np.cumsum(x)]; q = np.r_[0, np.cumsum(x * x)]; v = q[n:] - q[:-n] - (s[n:] - s[:-n]) ** 2 / n; r = fftconvolve(x, t[::-1], "valid") / np.sqrt(np.maximum(v, 1e-9)) / np.linalg.norm(t); r[v < 1e-3 * np.median(v)] = 0; return r
B, S = "stabilitory-newing-BELT/*BELT %d.*", "stabilitory-newing-BROTHER/*BROTHER %d-*"
P = [("BELT 2, 14 semitones", B % 2, 0, 328.17, .15, B % 2, 1, 2.245), ("BROTHER 32 in BELT 14", S % 32, 0, 1.15, .18, B % 14, 0, 1.437)]; keep = []
for name, f, c, a, w, g, d, k0 in P:
    s = rd(f, c)[int(a * R):int((a + w) * R)]; x = rd(g, d); T = []
    for k in k0 * np.linspace(.96, 1.04, 401): t = resample(s, int(round(len(s) * k))); T.append((k, t))
    r = slide(x, min(T, key=lambda u: abs(u[0] - k0))[1]); i = int(np.abs(r).argmax()); o = np.abs(r).copy(); o[max(0, i - R):i + R] = 0
    best = max(((float(np.abs(slide(x[max(0, i - 400):i + len(t) + 400], t)).max()), k) for k, t in T)); print(f"{name}: best {best[0]:.2f} at {i / R:.2f} s, {best[1]:.4f} times slower = {12 * np.log2(best[1]):.2f} semitones; more than a second away {o.max():.2f}; reversed {np.abs(slide(x, min(T, key=lambda u: abs(u[0] - k0))[1][::-1])).max():.2f}")
    t = min(T, key=lambda u: abs(u[0] - best[1]))[1]; seg = x[max(0, i - 400):i + len(t) + 400]; q = slide(seg, t); j = int(np.abs(q).argmax()); keep.append((s, t * np.sign(q[j]), seg[j:j + len(t)], best[1]))
BG, INK, DIM, BL, OR = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#338ced", "#e76624"; plt.rcParams.update({"font.family": "Noto Sans", "font.size": 22, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK})
z = lambda v: (v - v.mean()) / v.std(); fig = plt.figure(figsize=(10, 11))
s, t, x, k = keep[0]; n = int(.05 * R); m = int(n * k); e = max(range(0, len(t) - m, 200), key=lambda e: np.corrcoef(t[e:e + m], x[e:e + m])[0, 1]); b = int(e / k)
for i, (y, l, col, T, wd) in enumerate(((s[b:b + n], "BELT 2 at 5:28", BL, "A twentieth of a second", n), (t[e:e + m], "The same, slowed 2.24 times", BL, "", m), (x[e:e + m], "BELT 2 at 5:27, right side, as it is", OR, "", m))):
    ax = fig.add_axes([.02, .72 - i * .325, .96, .2]); ax.plot(z(y), color=col, lw=2.5); ax.set_xlim(0, m); ax.set_ylim(-3.5, 3.5); ax.axis("off"); fig.text(.02, .95 - i * .325, l, color=col, fontsize=26, va="center")
fig.savefig("analysis/sn-samples/matches.png", dpi=100)
