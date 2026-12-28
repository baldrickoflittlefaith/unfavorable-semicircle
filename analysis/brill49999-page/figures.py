#!/usr/bin/env python3
"""Draws the six pictures of the page on BRILL 49999, 1,000 pixels wide, dark. Run after analysis/fresh-reader/brill49999_by_hand.py and brill49999_settings.py:
  nice python -B analysis/brill49999-page/figures.py TEMP"""
import sys, numpy as np
from pathlib import Path
from scipy import signal
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
T = Path(sys.argv[1]); s = np.memmap(T/"s.raw", np.int16, "r").reshape(-1, 2); sr = 44100; B, P0 = .78331644, .71512; O = "analysis/brill49999-page/"; H = "analysis/brill-blocks/"
BG, INK, DIM, OR, BL, GR, YE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#ff8a3d", "#5aa9ff", "#4fd39b", "#e8b93a"
F = 34*72/100   # 34 pixels at 100 dots an inch
plt.rcParams.update({"font.size": F, "font.family": "Noto Sans", "text.color": INK, "axes.labelcolor": INK, "xtick.color": DIM, "ytick.color": DIM, "axes.edgecolor": "#555", "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG})
def fig(h, *a, **k): return plt.subplots(*a, figsize=(10, h/100), **k)
def bare(x): [x.spines[q].set_visible(False) for q in ("top", "right")]
def save(f, n): f.savefig(O+n, dpi=100); plt.close(f); print(n)
mn = lambda k: (P0+k*B)/60

# 1 map
f, x = fig(1120)
for l in list(open(H+"smap.tsv"))[1:]:
    a, b, c, d, u, v, z = l.split()
    if float(z) >= .035 and d == "-": x.plot([mn(int(a)), mn(int(b)+1)], [mn(float(u)+1), mn(float(v))], color=YE, lw=8, alpha=.75, solid_capstyle="butt")
for l in list(open(H+"placed.tsv"))[1:]:
    a, b, u, v, d, st = l.split(); a, b, u, v, d = int(a), int(b), float(u), float(v), int(d)
    if st != "OPEN": x.plot([mn(a), mn(b+1)], [mn(u+d), mn(v+1-d)], color=GR if u > 614 or a in (1061, 1073, 1546, 1609) else BL, lw=4, solid_capstyle="butt", zorder=3)
for t in (103.8, 632.5, 999.1): x.axvline(t/60, color=INK, lw=2, ls=(0, (2, 3)), zorder=1)
for t in (103.8, 632.5, 999.1): x.text(t/60, 22.5, "voice", ha="center")
x.set_xlim(0, 22.2); x.set_ylim(-.3, 22.3); x.set_xticks(range(0, 21, 5)); x.set_yticks(range(0, 21, 5)); x.grid(color="#2b2b2b"); bare(x)
x.set_xlabel("minutes in the video"); x.set_ylabel("time in the uncut sound, minutes")
for i, (c, t) in enumerate(((BL, "main sound, both sides"), (GR, "library alone, right side"), (YE, "library backward, loud, left side"))): f.add_artist(plt.Line2D([.125, .165], [.127-.038*i]*2, color=c, lw=(4, 4, 8)[i])); f.text(.185, .115-.038*i, t)
f.subplots_adjust(.12, .245, .985, .94); save(f, "map.png")

# 2 a join, both sides
f, ax = fig(760, 2, 1, sharex=True)
for x, ch, n in zip(ax, (0, 1), ("left", "right")):
    t0 = P0+255*B; i = np.arange(int((t0-.006)*sr), int((t0+.006)*sr)); x.plot((i/sr-t0)*1000, s[i, ch]/32768, color=BL, lw=4); x.axvline(0, color=OR, lw=3, zorder=0); x.set_title(n+" side", loc="left", fontsize=F, color=INK); bare(x)
ax[1].set_xlabel("milliseconds from grid point 255, 3:20.461"); f.subplots_adjust(.15, .16, .98, .93, hspace=.32); save(f, "join.png")

# 3 a turned passage
sos = signal.butter(4, (100, 2500), "band", fs=sr, output="sos"); g = lambda a, n: signal.sosfiltfilt(sos, s[a-4410:a+n+4410, 1].astype(float))[4410:4410+n]
f, ax = fig(760, 2, 1); m = 583.5025; t0, w = 428.0, .06; n = int(w*sr); a = g(int(t0*sr), n)/32768; b0 = 2*m-t0-w; b = g(int(round(b0*sr)), n)/32768; q = np.arange(n)/sr*1000
r = np.corrcoef(a, b[::-1])[0, 1]; print("turned passage, 60 ms drawn, likeness", round(r, 3), "returns from", b0)
ax[0].plot(q, a, color=BL, lw=4); ax[1].plot(q[::-1], b, color=OR, lw=4); lim = 1.1*max(abs(a).max(), abs(b).max())
for x, t in zip(ax, ("from 7:08.000, forward", "until 12:%06.3f, drawn from right to left" % (2*m-t0-720))): x.set_title(t, loc="left", fontsize=F, color=INK); x.set_ylim(-lim, lim); x.set_yticks([0]); bare(x)
ax[0].set_xticklabels([]); ax[1].set_xlabel("milliseconds"); f.subplots_adjust(.05, .16, .98, .93, hspace=.32); save(f, "turned.png")

# 4 the voice three times
f, ax = fig(1130, 3, 1, sharex=True)
for x, k, t in zip(ax, (0, 675, 1143), ("1:43 to 1:50", "675 blocks later", "1,143 blocks later")):
    a = int(round((102.9+k*B)*sr)); fr, tt, P = signal.spectrogram(s[a:a+int(6.9*sr), 1].astype(float), sr, "hann", 2048, 1792); ok = (fr >= 250) & (fr < 1800); D = 10*np.log10(P[ok]+1e-3); D = D-np.median(D, 1)[:, None]*.5
    x.imshow(D, origin="lower", aspect="auto", extent=(0, 6.9, .25, 1.8), cmap="magma", vmin=np.percentile(D, 50), vmax=np.percentile(D, 99.7), interpolation="bilinear"); x.set_title(t, loc="left", fontsize=F, color=INK); x.set_yticks([.5, 1, 1.5])
for c, t in (("4", 1.1), ("9", 2.7), ("9", 4.2), ("9", 5.75)): ax[0].text(t, 1.85, c, ha="center", color=OR, fontsize=F*1.15, fontweight="bold")
ax[0].set_title("1:43 to 1:50", loc="left", fontsize=F, color=INK, pad=38); ax[1].set_ylabel("pitch, thousand vibrations a second", y=.5); ax[2].set_xlabel("seconds"); f.subplots_adjust(.1, .1, .98, .92, hspace=.3); save(f, "voice.png")

# 5 the first file
h = np.loadtxt(T/"line.txt"); on = h[:, 3] > 0
f, x = fig(760); x.scatter(h[~on, 0]/1000, h[~on, 1]/2400, s=130, color="#777"); x.scatter(h[on, 0]/1000, h[on, 1]/2400, s=130, color=BL); x.set_xlabel("place in the clip ♐150399, thousand bytes".replace("♐", "")); x.set_ylabel("best place here, s"); x.set_ylim(-4, 152); bare(x); f.subplots_adjust(.13, .17, .98, .97); save(f, "first-file.png")

# 6 the table of the second file: 2,400 values a second, 68 to a row
z = signal.resample_poly(np.asarray(s[110*sr:132*sr, 1], float), 8, 147); a = int((117.7-110)*2400); best = max(range(68), key=lambda o: z[a+o:a+o+68*200].reshape(-1, 68).mean(0)[:4].sum()); R = z[a+best:a+best+68*200].reshape(-1, 68)
lo, hi = np.percentile(R, (20, 97)); f, x = fig(900); x.imshow(np.clip((R-lo)/(hi-lo), 0, 1), cmap="gray", aspect="auto", interpolation="nearest", extent=(0, 68, 200, 0)); x.set_xlabel("byte of the row, 0 to 67"); x.set_ylabel("row"); f.subplots_adjust(.13, .14, .98, .9)
for a, t in ((2, "class"), (26, "size"), (34, "offset")): x.text(a if t != "offset" else 29, -4, t, ha={"class": "center", "size": "right", "offset": "left"}[t], color=OR)
save(f, "table.png"); print("table begins at", 117.7+best/2400, "s")
