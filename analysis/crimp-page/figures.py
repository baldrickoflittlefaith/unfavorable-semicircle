"""Draws the figures of the pages CRIMP, HULL and BROAD.   python figures.py CRIMP.webm HULL.webm BROAD0.webm RECOVER.webm OUTDIR   (matplotlib, numpy, ffmpeg)"""
import sys, subprocess, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from rates import load, spectrum
B, O, G, D = "#5aa9ff", "#ff9a4d", "#4fd39b", "#a5a5a2"; FS = 44100
plt.rcParams.update({"figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#f3f3f1", "axes.labelcolor": "#f3f3f1", "xtick.color": "#cfcfcc", "ytick.color": "#cfcfcc", "axes.edgecolor": "#666", "font.family": "Noto Sans", "font.size": 23, "axes.spines.top": False, "axes.spines.right": False})
C, H, BR, RE, OUT = sys.argv[1:6]; fig = lambda h, n=1, **k: plt.subplots(n, 1, figsize=(10, h), **k)
def save(f, n): f.tight_layout(pad=.8); f.savefig(OUT + "/" + n, dpi=100); plt.close(f); print(n)
def right(p): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-af", "pan=mono|c0=c1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float) * 128 + 128
def film(p, n): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout, "u1").reshape(-1, n, n)
w = right(C); T = np.arange(len(w)) / FS
# 1. one change of letter
f, a = fig(7); s = slice(int(6.485 * FS), int(6.765 * FS)); t0 = 6.485; a.plot((T[s] - t0) * 1000, w[s], color=B, lw=1.6)
for v, n, x, c in ((73, "I = 73", 12, O), (83, "S = 83", 12, G)): a.axhline(v, color=c, lw=1.3, ls="--"); a.text(x if n[0] == "S" else 252, v + (3 if n[0] == "S" else -10), n, color=c, fontsize=25, ha="left" if n[0] == "S" else "center")
a.set(ylim=(0, 100), xlim=(0, 280), xlabel="Milliseconds, from 6.485 s", ylabel="Height, as a byte"); save(f, "crimp-pulses.png")
# 2. all the pulses, pauses taken out
e = np.flatnonzero(np.diff(np.r_[False, abs(w - 128) < 30, False].astype(int))).reshape(-1, 2); keep = np.ones(len(w), bool); cuts = []
for i, j in e:
    if j - i > 441: keep[i:j] = False; cuts.append((i, j))
z = w[keep]; q = np.flatnonzero(np.diff(np.r_[False, z > 45, False].astype(int))).reshape(-1, 2); q = q[q[:, 1] - q[:, 0] > 441]; h = np.array([np.median(z[i + (j - i) // 4: j - (j - i) // 4]) for i, j in q]); print(len(h), "pulses")
f, a = fig(7); a.plot(np.arange(len(h)), h, ".", color=B, ms=5)
for k in range(17): a.text(min(k * 50 + 25, 812), 87, "LIST"[k % 4], ha="center", color="#f3f3f1", fontsize=25)
for v, n in ((76, "L 76"), (73, "I 73"), (83, "S 83"), (84, "T 84")): a.axhline(v, color=O, lw=1, alpha=.8)
for i, j in cuts[1:-1]: x = (keep[:i].sum() - q[0, 0]) / 2646; a.axvline(x, ymax=.84, color=G, ls=":", lw=2.2)
a.set(ylim=(70.5, 89.5), xlim=(-8, 831), yticks=[73, 76, 83, 84], xlabel="Number of the pulse. Green: pauses"); a.set_yticklabels(["I 73", "L 76", "S 83", "T 84"]); a.get_yticklabels()[2].set_va("top"); a.get_yticklabels()[3].set_va("bottom"); save(f, "crimp-word.png")
# 3. the pulse cut in two
f, a = plt.subplots(1, 2, figsize=(10, 6), sharey=True); i, j = cuts[1]
for x, u0, u1, n in ((a[0], i - int(.1 * FS), i + int(.03 * FS), "Before the pause"), (a[1], j - int(.03 * FS), j + int(.1 * FS), "After the pause")): x.plot(T[u0:u1], w[u0:u1], color=B, lw=1.6); x.set_title(n, fontsize=25); x.set(ylim=(0, 140), xlim=(T[u0], T[u1])); x.locator_params(axis="x", nbins=2)
a[0].set_ylabel("Height, as a byte"); a[0].annotate("12 ms", (T[i] - .006, 80), (T[i] - .05, 105), color=O, fontsize=25, arrowprops=dict(arrowstyle="->", color=O, lw=2)); a[1].annotate("8 ms", (T[j] + .004, 80), (T[j] + .03, 105), color=O, fontsize=25, arrowprops=dict(arrowstyle="->", color=O, lw=2)); f.supxlabel("Seconds of the video", fontsize=25); save(f, "crimp-pause.png")
# 4. picture and sound together
v = film(C, 50); d = np.abs(np.diff(v.astype(float), axis=0)).mean((1, 2)); l = load(C, 0, 91); f, a = fig(7.6, 3, sharex=True)
a[0].fill_between(np.arange(1, 2700) / 30, d, color=O, lw=0, step="mid"); a[0].plot(np.arange(1, 2700) / 30, d, color=O, lw=.8); a[0].set_ylim(0, None)
for x, y in ((a[1], l), (a[2], w / 128 - 1)): n = len(y) // 882; m = y[:n * 882].reshape(n, 882); x.fill_between(np.arange(n) / 50, m.min(1), m.max(1), color=B, lw=0); x.set_ylim(-1.1, 1.1)
for x, n in zip(a, ("Picture: change from frame to frame", "Left channel", "Right channel")): x.set_title(n, loc="left", fontsize=25); x.set_yticks([])
a[2].set(xlim=(0, 90), xticks=range(0, 91, 15), xlabel="Seconds"); save(f, "crimp-together.png")
# 5. the flicker of RECOVER and CRIMP
r = film(RE, 52); K = (0, 1, 2, 3, 6, 9); f, a = plt.subplots(2, 6, figsize=(10, 4.8))
for k, n in enumerate(K):
    for y, im in ((0, v[n]), (1, r[120 + n][1:51, 1:51])): a[y, k].imshow(im[12:30, 27:45], cmap="gray", vmin=0, vmax=255, interpolation="nearest"); a[y, k].set(xticks=[], yticks=[]); [s.set_color("#666") for s in a[y, k].spines.values()]; [s.set_visible(True) for s in a[y, k].spines.values()]
    a[0, k].set_title("%d" % (n + 1), fontsize=25); a[1, k].set_xlabel("%d" % (121 + n), fontsize=25, color="#f3f3f1")
a[0, 0].set_ylabel("CRIMP", fontsize=25); a[1, 0].set_ylabel("RECOVER", fontsize=25); save(f, "flicker.png")
# 6 and 7. the rates
for name, p, t, dd, R, z0, zd, out in (("HULL", H, .2, 11.8, 1829.76, None, 16, "hull-rate.png"), ("BROAD", BR, 1900, 30, 4419.2, None, 7, "broad-rate.png")):
    y = load(p, t, dd); f, a = fig(9.5, 2); fr, r = spectrum(y); a[1].plot(fr, r, color=B, lw=1.2); k = np.argmin(abs(fr - R)); k = k - 9 + r[k - 9:k + 9].argmax(); a[1].annotate(f"{R:,.2f} a second", (fr[k], r[k]), (fr[k] + 350, r[k] * .88), color=O, fontsize=25); a[1].set(xticks=[2000, 4000, 6000], xlim=(300, 7000), ylim=(0, r[k] * 1.12), xlabel="Changes a second", ylabel="Times its\nsurroundings")
    # a stretch with many changes, away from the two ends
    q = (y * 128 + 128); n = int(zd / 1000 * FS); g = [(((q[i:i + n] > 15) & (q[i:i + n] < 240)).mean() * np.std(q[i:i + n]), i) for i in range(0, int(3 * FS), n // 2)]; i0 = max(g)[1]
    tt = np.arange(n) / FS * 1000; a[0].plot(tt, q[i0:i0 + n], color=B, lw=2.2)
    ph = np.angle(np.sum(np.minimum(np.diff(y) ** 2, np.percentile(np.diff(y) ** 2, 99)) * np.exp(-2j * np.pi * R * (np.arange(len(y) - 1) + .5) / FS)) if name == "HULL" else np.sum(np.diff(y[i0:i0 + 20 * n]) ** 2 * np.exp(-2j * np.pi * R * (np.arange(20 * n)[: len(np.diff(y[i0:i0 + 20 * n]))] + .5 + i0) / FS)))
    step = 1000 / R; first = (-ph / 2 / np.pi) * step - i0 / FS * 1000; first = first % step
    for x in np.arange(first, zd, step): a[0].axvline(x, color=O, lw=.9, alpha=.75)
    a[0].set(xlim=(0, zd), ylim=(-12, 262), yticks=[0, 128, 255], xlabel=f"Milliseconds, from {t + i0 / FS:,.2f} s", ylabel="Height, as a byte"); save(f, out)
