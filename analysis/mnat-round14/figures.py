"""Figures: moth-course.png and scope-examples.png. Run with scipy and matplotlib: python -B figures.py"""
import sys, subprocess, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); from moth_half import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
D = "analysis/mnat-round14/"; x = load(V["MOTH 0 WebM"], 6900.0, 679); S = spec(x[:, 1]); t = (np.arange(len(S)) + .5) * STEP * (W // 2) / SR + W / 4 / SR - .4928; hi = f <= 3000
from moth_top import lines
fig, ax = plt.subplots(2, 1, figsize=(10, 6.4), sharex=True, constrained_layout=True, facecolor="white"); hi = (f >= 60) & (f <= 16000); g = np.geomspace(60, 16000, 500); Z_ = np.array([np.interp(g, f, s_) for s_ in S])
for k, a in enumerate(ax):
    a.pcolormesh(t, g, Z_.T, cmap="Greys", vmin=-4, vmax=12, shading="nearest", rasterized=True); a.set_yscale("log"); a.set_yticks([100, 300, 1000, 3000, 10000], ["100", "300", "1,000", "3,000", "10,000"]); a.minorticks_off(); a.set_ylabel("Pitch (Hz)"); a.spines[["top", "right"]].set_visible(False)
q = np.linspace(t[0], t[-1], 700); D_ = []
for v in q: l = np.sort(lines(v, 1))[::-1]; D_.append(np.append(l, [np.nan] * 40)[:14])
D_ = np.array(D_); k_ = 0
for i in range(len(q)):
    l = D_[i][np.isfinite(D_[i]) & (D_[i] > 60) & (D_[i] < 16000)]; ax[1].plot(np.full(len(l), q[i]), l, ".", color="#eb6834", ms=2.2)
ax[0].set_title("Right channel of MOTH's second stretch. Dark lines: pitches that are louder than their surroundings", loc="left", fontsize=11); ax[1].set_title("The same, with the 14 highest lines calculated for one phaser setting (orange)", loc="left", fontsize=11); ax[1].set_xlabel("Seconds from the start of the stretch, at 1:55:00 of the video"); fig.savefig(D + "moth-course.png", dpi=110)
K = {l.split("\t")[0]: l.rstrip("\n").split("\t")[1:] for l in open(D + "scope_eye_key.tsv")}; pick = ["36", "46", "68", "88", "86", "83", "14", "81", "62", "43", "30", "53"]; s = 150; Z = 1.2; w = int(s * Z); fn = ImageFont.truetype(matplotlib.get_data_path() + "/fonts/ttf/DejaVuSans.ttf", 12); im = Image.new("L", (6 * (w + 6), 2 * (w + 24)), 255); d = ImageDraw.Draw(im)
for n, p in enumerate(pick):
    i = int(p) - 1; sh = Image.open(f"{D}scope_eye-{i // 72 + 1}.png"); X, Y = i % 72 % 12 * s, i % 72 // 12 * (s + 13); c = sh.crop((X, Y + 13, X + s - 2, Y + 13 + s - 2)).resize((w, w), Image.LANCZOS); a, b = n % 6 * (w + 6), n // 6 * (w + 24); im.paste(c, (a, b + 20)); k, name = K[p]; d.text((a + 2, b + 3), ("made here: " + name.split(",")[0]) if k == "PLANT" else name.split(",")[0].replace("+ BROTHER", "⊕BROTHER").replace("+", "⊕"), fill=0, font=fn)
im.save(D + "scope-examples.png")
